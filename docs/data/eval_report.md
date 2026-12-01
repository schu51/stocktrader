# Daily eval — 2026-12-01

Rules live: **sma200_exit** since 2026-11-12

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 1 | 100% | – | +0.46% | $16 |
| last 20 trades | 20 | 20% | 0.15 | -6.92% | $-3,828 |
| last 30 days | 21 | 19% | 0.14 | -6.88% | $-4,068 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 100 | 22% | 0.58 | -1.76% | $-5,855 |

Account $105,608, -9.4% from peak. 30 days: -4.0% vs SPY -2.2%. Since current rules: -1.3% vs SPY -2.7%.

Stop exits (last 10): filled -2.6% vs their stop on average, median -0.1%, worst -24.6% (VCYT), 1 gapped more than 2%. Stop known from the filled order for 8 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live -4.0% vs backtest of the same rules -0.6%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 867 | 60% | 1.33 | 11.8% | -18.0% | -8.9% | -8.2% | |
| be3 | 1019 | 65% | 1.15 | 5.0% | -18.0% | -8.6% | -5.1% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 15 days so far) |
| trail20 | 944 | 59% | 1.29 | 10.9% | -18.3% | -8.7% | -3.5% | 0/5 (fails: profit_factor, pf_first_half, pf_second_half, forward: 0 trades / 15 days so far) |
| spy3 | 631 | 63% | 1.46 | 12.3% | -17.3% | -7.4% | -6.3% | 0/5 (fails: pf_second_half, forward: 0 trades / 15 days so far) |
| spy1 | 1068 | 58% | 1.22 | 9.3% | -20.9% | -9.8% | -9.1% | 0/5 (fails: profit_factor, annual_return, drawdown, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 15 days so far) |
| earn_exit15 | 932 | 59% | 1.27 | 9.9% | -17.2% | -9.1% | -7.6% | 0/5 (fails: profit_factor, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 15 days so far) |
| risk40 | 881 | 59% | 1.38 | 12.3% | -18.6% | -9.1% | -7.3% | 0/5 (fails: profit_factor, forward: 0 trades / 15 days so far) |
| pullback | 959 | 59% | 1.13 | 4.5% | -17.8% | -9.5% | -5.8% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 15 days so far) |
| death_cross_exit | 882 | 60% | 1.20 | 7.5% | -18.0% | -9.0% | -9.2% | 0/5 (fails: profit_factor, annual_return, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 14 days so far) |
| golden20 | 72 | 58% | 1.54 | 2.1% | -6.9% | -2.9% | -1.2% | 0/5 (fails: enough_trades, annual_return, pf_first_half, walk_forward, not_concentrated, forward: 0 trades / 14 days so far) |
| sma50_exit | 897 | 57% | 1.33 | 12.1% | -17.9% | -8.6% | -7.8% | 0/5 (fails: profit_factor, win_rate, pf_second_half, walk_forward, forward: 0 trades / 14 days so far) |
| cap98_tight | 889 | 58% | 1.51 | 14.9% | -15.7% | -7.5% | -6.7% | 0/5 (fails: walk_forward, forward: 0 trades / 10 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

