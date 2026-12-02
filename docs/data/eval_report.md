# Daily eval — 2026-12-02

Rules live: **sma200_exit** since 2026-11-12

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 0 | | | | |
| last 20 trades | 20 | 20% | 0.15 | -6.92% | $-3,828 |
| last 30 days | 21 | 19% | 0.14 | -6.88% | $-4,068 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 100 | 22% | 0.58 | -1.76% | $-5,855 |

Account $106,094, -9.0% from peak. 30 days: -3.6% vs SPY -2.2%. Since current rules: -0.9% vs SPY -2.8%.

Stop exits (last 10): filled -2.6% vs their stop on average, median -0.1%, worst -24.6% (VCYT), 1 gapped more than 2%. Stop known from the filled order for 8 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live -3.6% vs backtest of the same rules -0.5%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 863 | 59% | 1.35 | 13.0% | -18.0% | -8.3% | -7.4% | |
| be3 | 1010 | 64% | 1.15 | 5.2% | -18.1% | -8.2% | -4.3% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 16 days so far) |
| trail20 | 944 | 59% | 1.25 | 9.5% | -17.8% | -8.1% | -3.3% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 16 days so far) |
| spy3 | 625 | 63% | 1.48 | 12.7% | -17.2% | -7.5% | -5.4% | 0/5 (fails: pf_second_half, forward: 0 trades / 16 days so far) |
| spy1 | 1057 | 58% | 1.27 | 11.7% | -20.8% | -8.9% | -8.1% | 0/5 (fails: profit_factor, drawdown, recent, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 16 days so far) |
| earn_exit15 | 924 | 59% | 1.26 | 9.4% | -17.1% | -8.8% | -4.0% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 16 days so far) |
| risk40 | 879 | 59% | 1.36 | 11.9% | -18.6% | -8.7% | -6.8% | 0/5 (fails: profit_factor, pf_second_half, forward: 0 trades / 16 days so far) |
| pullback | 941 | 59% | 1.26 | 10.2% | -17.7% | -9.2% | -8.3% | 0/5 (fails: profit_factor, annual_return, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 16 days so far) |
| death_cross_exit | 860 | 59% | 1.31 | 12.0% | -18.0% | -8.5% | -8.6% | 0/5 (fails: profit_factor, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 15 days so far) |
| golden20 | 72 | 57% | 1.65 | 2.6% | -6.9% | -2.9% | -1.2% | 0/5 (fails: enough_trades, annual_return, win_rate, pf_first_half, walk_forward, not_concentrated, forward: 0 trades / 15 days so far) |
| sma50_exit | 888 | 57% | 1.27 | 10.2% | -17.5% | -8.1% | -7.2% | 0/5 (fails: profit_factor, annual_return, win_rate, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 15 days so far) |
| cap98_tight | 871 | 59% | 1.52 | 15.3% | -14.6% | -7.8% | -3.2% | 0/5 (fails: forward: 0 trades / 11 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

