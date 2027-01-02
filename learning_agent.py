"""
Learning Agent
==============
Weekly self-tuning agent for the screener's ranking weights.

Reads closed, fully-instrumented trades from trades.json, regresses realized
pnl_pct on standardized entry features (rs_rank, thesis_score), and writes
versioned weights to weights.json. Champion/provisional states plus a 10-trade
probation window provide auto-rollback.

Guardrails:
  - sample-size gate: >= 30 closed instrumented trades ranked by the active
    weight version (older versions' trades are not pooled in)
  - significance gate: both coefficients' |t| > 2.05
  - second opinion: new weights are not applied if the weekly candidate-outcome
    data says they would have picked worse names than the current weights
  - auto-rollback: a provisional weight underperforming the champion over its
    first 10 trades is reverted and locked (the champion's baseline is its own
    closed trades' mean pnl, recorded when the provisional is applied)
  - unbounded steps (per user decision) — rollback carries the safety load

The agent never edits source code — only weights.json.
"""

import json
import contracts
import logging
import os
import sys
from datetime import date, datetime
from pathlib import Path
from typing import Dict, List, Optional

logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(levelname)s  %(message)s")
logger = logging.getLogger(__name__)

ROOT        = Path(__file__).parent.resolve()
DOCS_DATA   = ROOT / "docs" / "data"
WEIGHTS_FILE = DOCS_DATA / "weights.json"
TRADES_FILE  = DOCS_DATA / "trades.json"
REPORT_FILE  = DOCS_DATA / "learning_report.json"

MIN_SAMPLE      = 30     # closed instrumented trades before any change
PROBATION       = 10     # provisional trades before judgment
LOCK_TOLERANCE  = 0.03   # derived weights within this of a rejected set are skipped


def default_weights() -> Dict:
    return {
        "active":   {"version": 1, "w_rs": 0.60, "w_thesis": 0.40,
                     "state": "champion", "applied_at": None,
                     "derived_from_trades": 0},
        "champion": {"version": 1, "w_rs": 0.60, "w_thesis": 0.40,
                     "state": "champion", "mean_pnl": None, "n_trades": 0},
        "rejected": [],
        "history":  [{"version": 1, "w_rs": 0.60, "w_thesis": 0.40, "note": "seed default"}],
    }


def load_weights(path: Path = WEIGHTS_FILE) -> Dict:
    """Load weights.json, or return the seed default if absent/malformed."""
    try:
        if path.exists():
            data = contracts.read(path)
            if "active" in data and "w_rs" in data["active"]:
                return data
    except Exception as e:
        logger.warning(f"Could not read weights.json ({e}) — using default")
    return default_weights()


def save_weights(path: Path, data: Dict):
    """Write weights.json atomically (temp + rename)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(data, indent=2))
    os.replace(tmp, path)


def is_locked(w_rs: float, w_thesis: float, rejected: List[Dict]) -> bool:
    """True if (w_rs, w_thesis) is within LOCK_TOLERANCE of any rejected set."""
    for r in rejected:
        if (abs(w_rs - r["w_rs"]) <= LOCK_TOLERANCE
                and abs(w_thesis - r["w_thesis"]) <= LOCK_TOLERANCE):
            return True
    return False


def closed_instrumented_trades(trades: List[Dict]) -> List[Dict]:
    """Closed trades that carry weight_version (i.e. post-instrumentation)."""
    return [
        t for t in trades
        if t.get("status") == "CLOSED"
        and t.get("weight_version") is not None
        and t.get("pnl_pct") is not None
        and t.get("rs_rank") is not None
        and t.get("thesis_score") is not None
        and not t.get("sleeve")            # the diamond sleeve is a different strategy with its own record
    ]


def mean_pnl_for_version(trades: List[Dict], version: int) -> Optional[float]:
    """Mean pnl_pct of closed trades tagged with the given weight version."""
    vals = [t["pnl_pct"] for t in trades if t.get("weight_version") == version]
    if not vals:
        return None
    return sum(vals) / len(vals)


def _record_champion_baseline(weights: Dict, trades: List[Dict]) -> Optional[float]:
    """Store the champion's mean pnl_pct (and trade count) from its own closed trades."""
    champion = weights["champion"]
    mean = mean_pnl_for_version(trades, champion["version"])
    if mean is not None:
        champion["mean_pnl"] = mean
        champion["n_trades"] = sum(1 for t in trades if t.get("weight_version") == champion["version"])
    return mean


def judge_provisional(weights: Dict, trades: List[Dict]):
    """
    Evaluate a provisional weight set against its champion.

    Returns (updated_weights, action) where action is one of:
      "probation" — provisional has < PROBATION trades; no change
      "promoted"  — provisional >= champion mean pnl; becomes champion
      "reverted"  — provisional < champion mean pnl; champion restored, set locked
    """
    active = weights["active"]
    if active.get("state") != "provisional":
        return weights, "none"

    prov_version = active["version"]
    prov_trades  = [t for t in trades if t.get("weight_version") == prov_version]

    if len(prov_trades) < PROBATION:
        return weights, "probation"

    prov_mean = mean_pnl_for_version(trades, prov_version)
    champ_mean = weights["champion"].get("mean_pnl")
    if champ_mean is None:
        # Baseline never recorded (e.g. the seed champion) — derive it from the
        # champion's own trades so the provisional is not promoted unopposed.
        champ_mean = _record_champion_baseline(weights, trades)
    if champ_mean is None or prov_mean >= champ_mean:
        weights["champion"] = {
            "version":  active["version"],
            "w_rs":     active["w_rs"],
            "w_thesis": active["w_thesis"],
            "state":    "champion",
            "mean_pnl": prov_mean,
            "n_trades": len(prov_trades),
            "promoted_at": datetime.now().isoformat(),
        }
        weights["active"] = dict(weights["champion"])
        return weights, "promoted"
    else:
        weights["rejected"].append({
            "w_rs":       active["w_rs"],
            "w_thesis":   active["w_thesis"],
            "rejected_at": datetime.now().isoformat(),
            "mean_pnl":   prov_mean,
        })
        champ = weights["champion"]
        weights["active"] = {
            "version":  champ["version"],
            "w_rs":     champ["w_rs"],
            "w_thesis": champ["w_thesis"],
            "state":    "champion",
            "applied_at": datetime.now().isoformat(),
            "derived_from_trades": champ.get("n_trades", 0),
        }
        return weights, "reverted"


def _write_report(report: Dict, report_path: Path = REPORT_FILE):
    try:
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(json.dumps(report, indent=2))
    except Exception as e:
        logger.warning(f"Could not write report: {e}")


def run(trades: List[Dict], weights_path: Path = WEIGHTS_FILE, candidate_evidence=None, today=None) -> Dict:
    """
    Core agent logic: given the full trades list and a weights file path, run the
    gates and rollback, persist weights, return the report dict.

    candidate_evidence(w_rs_new, w_rs_current) -> dict, optional: a second
    opinion from the much larger set of screener candidates. New weights are
    not applied when it reports that they would have picked worse names.
    """
    import numpy as np
    from learning_stats import ols_fit, zscore, derive_weights

    report_path = weights_path.parent / REPORT_FILE.name
    weights = load_weights(weights_path)
    instrumented = closed_instrumented_trades(trades)

    report = {
        "generated_at": datetime.now().isoformat(),
        "trades_so_far": len(instrumented),
    }

    # --- Hold: weights set by an owner decision are left alone until its review date ---
    hold = str(weights.get("hold_until") or "")
    if hold and (today or date.today()).isoformat() < hold:
        report["status"] = "held"
        report["hold_until"] = hold
        report["active_version"] = weights["active"]["version"]
        _write_report(report, report_path)
        return report

    # --- Rollback check FIRST: judge any provisional on probation ---
    if weights["active"].get("state") == "provisional":
        weights, action = judge_provisional(weights, instrumented)
        if action == "probation":
            report["status"] = "probation"
            save_weights(weights_path, weights)
            _write_report(report, report_path)
            return report
        if action in ("promoted", "reverted"):
            report["status"] = action
            report["active_version"] = weights["active"]["version"]
            save_weights(weights_path, weights)
            _write_report(report, report_path)
            return report

    # --- Learn only from trades ranked by the weights now in use ---
    # Trades from retired weight versions were picked by a different ranking and,
    # mostly, under other exit and stop rules; pooling them let the old 60/40
    # trades argue for 10/90 while no single version showed anything (2027-01-02).
    current = weights["active"]["version"]
    sample = [t for t in instrumented if t.get("weight_version") == current]
    report["trades_current_weights"] = len(sample)
    report["active_version"] = current

    # --- Sample-size gate ---
    if len(sample) < MIN_SAMPLE:
        report["status"] = "accumulating"
        save_weights(weights_path, weights)
        _write_report(report, report_path)
        return report

    # --- Regression ---
    rs   = np.array([t["rs_rank"] for t in sample], dtype=float)
    th   = np.array([t["thesis_score"] for t in sample], dtype=float)
    pnl  = np.array([t["pnl_pct"] for t in sample], dtype=float)
    X = np.column_stack([zscore(rs), zscore(th)])
    fit = ols_fit(X, pnl)

    derived = derive_weights(
        coef_rs=fit["coef"][0], t_rs=fit["t"][0],
        coef_thesis=fit["coef"][1], t_thesis=fit["t"][1],
    )

    if derived is None:
        report["status"] = "no_significance"
        report["t_rs"] = float(fit["t"][0])
        report["t_thesis"] = float(fit["t"][1])
        save_weights(weights_path, weights)
        _write_report(report, report_path)
        return report

    w_rs, w_thesis = derived

    # --- Lock check ---
    if is_locked(w_rs, w_thesis, weights["rejected"]):
        report["status"] = "locked_skip"
        report["derived"] = {"w_rs": w_rs, "w_thesis": w_thesis}
        save_weights(weights_path, weights)
        _write_report(report, report_path)
        return report

    # --- Second opinion: a few dozen trades must not overrule ~1,000 candidates ---
    if candidate_evidence is not None:
        try:
            evidence = candidate_evidence(w_rs, weights["active"]["w_rs"])
        except Exception as e:
            evidence = {"available": False, "contradicts": False, "error": str(e)}
            logger.warning(f"Candidate evidence unavailable: {e}")
        report["candidate_evidence"] = evidence
        if evidence.get("contradicts"):
            report["status"] = "blocked_by_candidate_evidence"
            report["derived"] = {"w_rs": w_rs, "w_thesis": w_thesis}
            report["t_rs"] = float(fit["t"][0])
            report["t_thesis"] = float(fit["t"][1])
            save_weights(weights_path, weights)
            _write_report(report, report_path)
            return report

    # --- Apply new provisional weights ---
    # Record what the outgoing champion earned, so probation has a real bar to clear.
    _record_champion_baseline(weights, instrumented)
    # Never reuse a number: trades stay tagged with retired versions, and a
    # reused number would count them toward the new weights' probation.
    used = [h.get("version", 0) for h in weights.get("history", [])]
    new_version = max(used + [weights["active"]["version"], weights["champion"]["version"]]) + 1
    weights["active"] = {
        "version":  new_version,
        "w_rs":     round(w_rs, 4),
        "w_thesis": round(w_thesis, 4),
        "state":    "provisional",
        "applied_at": datetime.now().isoformat(),
        "derived_from_trades": len(sample),
        "trades_under_this_version": 0,
    }
    weights["history"].append({
        "version": new_version, "w_rs": round(w_rs, 4), "w_thesis": round(w_thesis, 4),
        "t_rs": float(fit["t"][0]), "t_thesis": float(fit["t"][1]),
        "applied_at": datetime.now().isoformat(),
    })
    save_weights(weights_path, weights)

    report["status"] = "applied"
    report["active_version"] = new_version
    report["new_weights"] = {"w_rs": round(w_rs, 4), "w_thesis": round(w_thesis, 4)}
    report["t_rs"] = float(fit["t"][0])
    report["t_thesis"] = float(fit["t"][1])
    _write_report(report, report_path)
    return report


def _candidate_evidence(w_rs_new: float, w_rs_current: float) -> Dict:
    """Compare two weightings on research/candidate_outcomes.csv (built weekly, before this agent)."""
    import pandas as pd
    from candidate_outcomes import OUT_FILE, compare_weights
    return compare_weights(pd.read_csv(OUT_FILE), w_rs_new, w_rs_current)


def main():
    logger.info("=== Learning Agent Starting ===")
    trades = contracts.read(TRADES_FILE) if TRADES_FILE.exists() else []
    report = run(trades, candidate_evidence=_candidate_evidence)
    logger.info(f"Status: {report['status']} | instrumented trades: {report['trades_so_far']}")
    if report.get("new_weights"):
        logger.info(f"New weights: {report['new_weights']}")
    logger.info("=== Learning Agent Complete ===")


if __name__ == "__main__":
    main()
