# Daily eval — 2026-12-07

Rules live: **sma200_exit** since 2026-11-12

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 0 | | | | |
| last 20 trades | 20 | 20% | 0.15 | -6.92% | $-3,828 |
| last 30 days | 10 | 40% | 0.34 | -4.79% | $-1,336 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 100 | 22% | 0.58 | -1.76% | $-5,855 |

Account $106,593, -8.6% from peak. 30 days: +1.1% vs SPY -1.9%. Since current rules: -0.4% vs SPY -5.1%.

Stop exits (last 10): filled -2.6% vs their stop on average, median -0.1%, worst -24.6% (VCYT), 1 gapped more than 2%. Stop known from the filled order for 8 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live +1.1% vs backtest of the same rules +0.1%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 877 | 59% | 1.34 | 11.9% | -19.3% | -8.9% | -1.5% | |
| be3 | 1003 | 65% | 1.15 | 5.1% | -17.9% | -8.3% | -1.8% | 0/5 (fails: profit_factor, annual_return, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 19 days so far) |
| trail20 | 945 | 59% | 1.16 | 6.2% | -17.7% | -8.1% | -0.2% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 19 days so far) |
| spy3 | 642 | 62% | 1.42 | 11.4% | -17.4% | -7.4% | -0.1% | 0/5 (fails: profit_factor, pf_second_half, forward: 0 trades / 19 days so far) |
| spy1 | 1090 | 58% | 1.19 | 7.8% | -22.1% | -9.2% | -4.7% | 0/5 (fails: profit_factor, annual_return, drawdown, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 19 days so far) |
| earn_exit15 | 932 | 59% | 1.18 | 7.2% | -17.4% | -9.4% | +0.2% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 19 days so far) |
| risk40 | 866 | 59% | 1.36 | 12.5% | -17.9% | -8.5% | -1.2% | 0/5 (fails: profit_factor, forward: 0 trades / 19 days so far) |
| pullback | 914 | 59% | 1.27 | 10.4% | -18.3% | -9.2% | -1.6% | 0/5 (fails: profit_factor, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 19 days so far) |
| death_cross_exit | 877 | 59% | 1.33 | 11.5% | -19.4% | -8.9% | -1.6% | 0/5 (fails: profit_factor, recent, pf_first_half, pf_second_half, not_concentrated, forward: 0 trades / 18 days so far) |
| golden20 | 74 | 57% | 1.76 | 3.1% | -6.9% | -2.9% | -1.7% | 0/5 (fails: enough_trades, annual_return, win_rate, recent, pf_first_half, walk_forward, not_concentrated, forward: 0 trades / 18 days so far) |
| sma50_exit | 888 | 56% | 1.32 | 12.3% | -17.3% | -8.0% | -1.4% | 0/5 (fails: profit_factor, win_rate, pf_first_half, walk_forward, forward: 0 trades / 18 days so far) |
| cap98_tight | 893 | 58% | 1.55 | 14.9% | -15.9% | -8.3% | -2.8% | 0/5 (fails: recent, pf_first_half, walk_forward, forward: 0 trades / 14 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

