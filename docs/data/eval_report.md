# Daily eval — 2026-12-15

Rules live: **sma200_exit** since 2026-11-12

**Alerts**

- Account is 11.0% below its peak

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 0 | | | | |
| last 20 trades | 20 | 35% | 0.25 | -6.45% | $-3,363 |
| last 30 days | 13 | 54% | 0.54 | -3.25% | $-964 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 104 | 24% | 0.6 | -1.70% | $-5,718 |

Account $103,809, -11.0% from peak. 30 days: -3.0% vs SPY -8.7%. Since current rules: -3.0% vs SPY -9.4%.

Stop exits (last 10): filled -0.2% vs their stop on average, median -0.1%, worst -0.9% (ACN), 0 gapped more than 2%. Stop known from the filled order for 10 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live -3.0% vs backtest of the same rules +0.0%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 848 | 59% | 1.29 | 10.0% | -18.3% | -8.6% | -0.1% | |
| be3 | 967 | 64% | 1.18 | 6.4% | -17.9% | -8.3% | -1.4% | 0/5 (fails: profit_factor, annual_return, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 25 days so far) |
| trail20 | 910 | 59% | 1.25 | 8.8% | -18.6% | -8.8% | +1.3% | 0/5 (fails: profit_factor, pf_first_half, walk_forward, forward: 0 trades / 25 days so far) |
| spy3 | 621 | 62% | 1.44 | 11.1% | -17.4% | -7.0% | +0.7% | 0/5 (fails: pf_second_half, forward: 0 trades / 25 days so far) |
| spy1 | 1062 | 58% | 1.22 | 8.3% | -20.2% | -9.1% | -4.3% | 0/5 (fails: profit_factor, drawdown, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 25 days so far) |
| earn_exit15 | 902 | 59% | 1.26 | 9.4% | -17.6% | -8.3% | +0.9% | 0/5 (fails: profit_factor, pf_first_half, pf_second_half, not_concentrated, forward: 0 trades / 25 days so far) |
| risk40 | 839 | 59% | 1.38 | 11.9% | -17.3% | -8.5% | -0.0% | 0/5 (fails: profit_factor, forward: 0 trades / 25 days so far) |
| pullback | 887 | 59% | 1.25 | 8.8% | -19.0% | -9.2% | -0.4% | 0/5 (fails: profit_factor, recent, pf_first_half, walk_forward, not_concentrated, forward: 0 trades / 25 days so far) |
| death_cross_exit | 848 | 59% | 1.29 | 9.8% | -18.4% | -8.6% | -0.1% | 0/5 (fails: profit_factor, recent, pf_first_half, forward: 0 trades / 24 days so far) |
| golden20 | 78 | 54% | 1.55 | 2.5% | -6.9% | -3.0% | -2.0% | 0/5 (fails: enough_trades, annual_return, win_rate, recent, pf_first_half, walk_forward, not_concentrated, forward: 0 trades / 24 days so far) |
| sma50_exit | 872 | 57% | 1.35 | 12.4% | -17.9% | -8.0% | -0.1% | 0/5 (fails: profit_factor, win_rate, forward: 0 trades / 24 days so far) |
| cap98_tight | 867 | 59% | 1.72 | 19.1% | -14.8% | -7.9% | -4.6% | 0/5 (fails: recent, forward: 0 trades / 20 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

