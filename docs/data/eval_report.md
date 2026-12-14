# Daily eval — 2026-12-14

Rules live: **sma200_exit** since 2026-11-12

**Alerts**

- Account is 10.7% below its peak

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 2 | 50% | 1.35 | -0.80% | $104 |
| last 20 trades | 20 | 35% | 0.25 | -6.45% | $-3,363 |
| last 30 days | 13 | 54% | 0.54 | -3.25% | $-964 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 104 | 24% | 0.6 | -1.70% | $-5,718 |

Account $104,095, -10.7% from peak. 30 days: -2.7% vs SPY -7.5%. Since current rules: -2.8% vs SPY -8.2%.

Stop exits (last 10): filled -0.2% vs their stop on average, median -0.1%, worst -0.9% (ACN), 0 gapped more than 2%. Stop known from the filled order for 10 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live -2.7% vs backtest of the same rules +0.0%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 848 | 58% | 1.27 | 9.0% | -19.1% | -8.8% | -0.2% | |
| be3 | 959 | 64% | 1.22 | 7.5% | -17.6% | -8.4% | -1.4% | 0/5 (fails: profit_factor, recent, pf_first_half, walk_forward, not_concentrated, forward: 0 trades / 24 days so far) |
| trail20 | 912 | 59% | 1.23 | 8.1% | -17.9% | -8.3% | +1.2% | 0/5 (fails: profit_factor, pf_first_half, walk_forward, forward: 0 trades / 24 days so far) |
| spy3 | 618 | 61% | 1.43 | 11.2% | -17.4% | -6.7% | +0.7% | 0/5 (fails: pf_second_half, forward: 0 trades / 24 days so far) |
| spy1 | 1061 | 57% | 1.20 | 7.5% | -20.2% | -9.6% | -4.4% | 0/5 (fails: profit_factor, drawdown, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 24 days so far) |
| earn_exit15 | 903 | 59% | 1.24 | 8.9% | -17.6% | -8.2% | +1.7% | 0/5 (fails: profit_factor, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 24 days so far) |
| risk40 | 838 | 59% | 1.35 | 11.2% | -17.7% | -8.7% | -0.0% | 0/5 (fails: profit_factor, forward: 0 trades / 24 days so far) |
| pullback | 889 | 58% | 1.27 | 9.7% | -18.4% | -9.1% | -0.9% | 0/5 (fails: profit_factor, recent, pf_first_half, walk_forward, forward: 0 trades / 24 days so far) |
| death_cross_exit | 848 | 58% | 1.26 | 8.7% | -19.1% | -8.8% | -0.2% | 0/5 (fails: profit_factor, pf_first_half, not_concentrated, forward: 0 trades / 23 days so far) |
| golden20 | 78 | 54% | 1.55 | 2.5% | -6.9% | -3.1% | -2.0% | 0/5 (fails: enough_trades, annual_return, win_rate, recent, pf_first_half, walk_forward, not_concentrated, forward: 0 trades / 23 days so far) |
| sma50_exit | 866 | 56% | 1.36 | 12.2% | -17.5% | -8.4% | -0.1% | 0/5 (fails: profit_factor, win_rate, forward: 0 trades / 23 days so far) |
| cap98_tight | 870 | 58% | 1.58 | 16.6% | -16.0% | -6.9% | -2.7% | 0/5 (fails: recent, pf_first_half, walk_forward, forward: 0 trades / 19 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

