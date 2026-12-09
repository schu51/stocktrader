# Daily eval — 2026-12-09

Rules live: **sma200_exit** since 2026-11-12

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 1 | 100% | – | +0.40% | $15 |
| last 20 trades | 20 | 25% | 0.16 | -6.78% | $-3,670 |
| last 30 days | 11 | 46% | 0.35 | -4.32% | $-1,321 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 101 | 23% | 0.58 | -1.74% | $-5,840 |

Account $106,104, -9.0% from peak. 30 days: +0.6% vs SPY -1.4%. Since current rules: -0.9% vs SPY -4.6%.

Stop exits (last 10): filled -0.2% vs their stop on average, median -0.1%, worst -0.9% (ACN), 0 gapped more than 2%. Stop known from the filled order for 9 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live +0.6% vs backtest of the same rules +0.0%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 869 | 58% | 1.32 | 11.3% | -19.1% | -8.5% | -2.5% | |
| be3 | 991 | 64% | 1.11 | 3.9% | -17.9% | -8.2% | -1.8% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 21 days so far) |
| trail20 | 934 | 59% | 1.21 | 8.0% | -17.2% | -8.0% | -0.7% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 21 days so far) |
| spy3 | 639 | 61% | 1.41 | 11.0% | -17.2% | -7.4% | -0.8% | 0/5 (fails: profit_factor, pf_second_half, forward: 0 trades / 21 days so far) |
| spy1 | 1085 | 57% | 1.16 | 7.0% | -20.2% | -9.0% | -5.0% | 0/5 (fails: profit_factor, annual_return, drawdown, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 21 days so far) |
| earn_exit15 | 933 | 59% | 1.18 | 7.2% | -17.3% | -9.4% | -0.5% | 0/5 (fails: profit_factor, annual_return, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 21 days so far) |
| risk40 | 871 | 58% | 1.34 | 11.5% | -17.4% | -8.2% | -1.9% | 0/5 (fails: profit_factor, forward: 0 trades / 21 days so far) |
| pullback | 911 | 58% | 1.27 | 10.3% | -18.1% | -9.2% | -2.5% | 0/5 (fails: profit_factor, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 21 days so far) |
| death_cross_exit | 869 | 58% | 1.30 | 10.7% | -19.1% | -8.4% | -2.3% | 0/5 (fails: profit_factor, pf_first_half, pf_second_half, not_concentrated, forward: 0 trades / 20 days so far) |
| golden20 | 74 | 57% | 1.76 | 3.1% | -6.9% | -2.9% | -2.0% | 0/5 (fails: enough_trades, annual_return, pf_first_half, walk_forward, not_concentrated, forward: 0 trades / 20 days so far) |
| sma50_exit | 889 | 56% | 1.35 | 12.8% | -17.8% | -8.0% | -2.4% | 0/5 (fails: profit_factor, win_rate, forward: 0 trades / 20 days so far) |
| cap98_tight | 894 | 59% | 1.58 | 15.5% | -16.1% | -8.2% | -3.7% | 0/5 (fails: recent, walk_forward, forward: 0 trades / 16 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

