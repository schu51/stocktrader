# Daily eval — 2026-12-04

Rules live: **sma200_exit** since 2026-11-12

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 0 | | | | |
| last 20 trades | 20 | 20% | 0.15 | -6.92% | $-3,828 |
| last 30 days | 19 | 21% | 0.16 | -7.16% | $-3,685 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 100 | 22% | 0.58 | -1.76% | $-5,855 |

Account $106,666, -8.5% from peak. 30 days: -0.4% vs SPY -3.5%. Since current rules: -0.3% vs SPY -4.2%.

Stop exits (last 10): filled -2.6% vs their stop on average, median -0.1%, worst -24.6% (VCYT), 1 gapped more than 2%. Stop known from the filled order for 8 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live -0.4% vs backtest of the same rules -0.3%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 869 | 59% | 1.35 | 12.2% | -18.8% | -8.6% | -7.9% | |
| be3 | 1011 | 64% | 1.16 | 5.3% | -18.0% | -8.1% | -4.7% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 18 days so far) |
| trail20 | 943 | 59% | 1.25 | 9.5% | -17.7% | -8.2% | -4.1% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 18 days so far) |
| spy3 | 622 | 63% | 1.47 | 12.2% | -17.3% | -7.4% | -5.9% | 0/5 (fails: pf_second_half, forward: 0 trades / 18 days so far) |
| spy1 | 1066 | 58% | 1.23 | 9.1% | -20.8% | -9.0% | -8.0% | 0/5 (fails: profit_factor, annual_return, drawdown, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 18 days so far) |
| earn_exit15 | 927 | 59% | 1.27 | 9.9% | -17.1% | -8.9% | -6.7% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 18 days so far) |
| risk40 | 876 | 59% | 1.36 | 12.2% | -18.3% | -8.7% | -7.7% | 0/5 (fails: profit_factor, pf_second_half, forward: 0 trades / 18 days so far) |
| pullback | 939 | 59% | 1.28 | 10.7% | -17.7% | -9.2% | -8.8% | 0/5 (fails: profit_factor, recent, pf_first_half, pf_second_half, not_concentrated, forward: 0 trades / 18 days so far) |
| death_cross_exit | 865 | 59% | 1.32 | 11.5% | -18.8% | -8.6% | -8.0% | 0/5 (fails: profit_factor, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 17 days so far) |
| golden20 | 72 | 57% | 1.65 | 2.6% | -6.9% | -2.9% | -1.5% | 0/5 (fails: enough_trades, annual_return, win_rate, pf_first_half, walk_forward, not_concentrated, forward: 0 trades / 17 days so far) |
| sma50_exit | 888 | 57% | 1.27 | 10.2% | -17.5% | -8.1% | -8.5% | 0/5 (fails: profit_factor, annual_return, win_rate, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 17 days so far) |
| cap98_tight | 874 | 59% | 1.57 | 17.0% | -14.6% | -7.8% | -7.1% | 0/5 (fails: forward: 0 trades / 13 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

