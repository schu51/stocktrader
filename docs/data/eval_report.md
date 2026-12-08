# Daily eval — 2026-12-08

Rules live: **sma200_exit** since 2026-11-12

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 0 | | | | |
| last 20 trades | 20 | 20% | 0.15 | -6.92% | $-3,828 |
| last 30 days | 10 | 40% | 0.34 | -4.79% | $-1,336 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 100 | 22% | 0.58 | -1.76% | $-5,855 |

Account $105,607, -9.4% from peak. 30 days: +0.1% vs SPY -1.5%. Since current rules: -1.3% vs SPY -4.7%.

Stop exits (last 10): filled -2.6% vs their stop on average, median -0.1%, worst -24.6% (VCYT), 1 gapped more than 2%. Stop known from the filled order for 8 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live +0.1% vs backtest of the same rules +0.0%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 869 | 59% | 1.34 | 11.7% | -19.0% | -8.6% | -1.6% | |
| be3 | 990 | 64% | 1.12 | 4.3% | -17.9% | -8.1% | -1.2% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 20 days so far) |
| trail20 | 942 | 59% | 1.21 | 8.2% | -17.1% | -8.1% | -0.1% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 20 days so far) |
| spy3 | 640 | 62% | 1.40 | 10.5% | -17.2% | -7.4% | -0.0% | 0/5 (fails: profit_factor, pf_second_half, forward: 0 trades / 20 days so far) |
| spy1 | 1083 | 57% | 1.18 | 7.6% | -20.2% | -9.5% | -4.5% | 0/5 (fails: profit_factor, annual_return, drawdown, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 20 days so far) |
| earn_exit15 | 931 | 59% | 1.21 | 8.3% | -16.9% | -9.3% | +0.2% | 0/5 (fails: profit_factor, annual_return, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 20 days so far) |
| risk40 | 863 | 59% | 1.37 | 12.9% | -17.7% | -7.8% | -1.1% | 0/5 (fails: profit_factor, pf_second_half, forward: 0 trades / 20 days so far) |
| pullback | 916 | 59% | 1.34 | 12.4% | -19.4% | -9.3% | -1.6% | 0/5 (fails: profit_factor, forward: 0 trades / 20 days so far) |
| death_cross_exit | 870 | 59% | 1.32 | 11.1% | -19.0% | -8.6% | -1.4% | 0/5 (fails: profit_factor, pf_first_half, pf_second_half, not_concentrated, forward: 0 trades / 19 days so far) |
| golden20 | 74 | 57% | 1.76 | 3.1% | -6.9% | -2.9% | -1.7% | 0/5 (fails: enough_trades, annual_return, win_rate, recent, pf_first_half, walk_forward, not_concentrated, forward: 0 trades / 19 days so far) |
| sma50_exit | 889 | 56% | 1.35 | 12.8% | -17.8% | -8.0% | -1.4% | 0/5 (fails: profit_factor, win_rate, pf_second_half, forward: 0 trades / 19 days so far) |
| cap98_tight | 883 | 58% | 1.59 | 15.7% | -16.3% | -8.4% | -2.1% | 0/5 (fails: recent, pf_first_half, walk_forward, forward: 0 trades / 15 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

