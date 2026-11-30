# Daily eval — 2026-11-30

Rules live: **sma200_exit** since 2026-11-12

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 1 | 0% | 0.0 | -7.39% | $-279 |
| last 20 trades | 20 | 15% | 0.14 | -7.25% | $-4,084 |
| last 30 days | 20 | 15% | 0.14 | -7.25% | $-4,084 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 99 | 21% | 0.58 | -1.79% | $-5,871 |

Account $105,514, -9.5% from peak. 30 days: -4.1% vs SPY -3.0%. Since current rules: -1.4% vs SPY -3.5%.

Stop exits (last 10): filled -2.8% vs their stop on average, median -0.2%, worst -24.6% (VCYT), 1 gapped more than 2%. Stop known from the filled order for 7 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live -4.1% vs backtest of the same rules -0.5%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 874 | 59% | 1.36 | 12.9% | -18.4% | -8.8% | -6.8% | |
| be3 | 1028 | 64% | 1.14 | 4.6% | -18.1% | -8.6% | -4.7% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 14 days so far) |
| trail20 | 949 | 59% | 1.28 | 10.5% | -17.8% | -8.7% | -1.9% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 14 days so far) |
| spy3 | 638 | 62% | 1.49 | 13.2% | -17.7% | -7.3% | -5.9% | 0/5 (fails: pf_second_half, forward: 0 trades / 14 days so far) |
| spy1 | 1090 | 57% | 1.27 | 10.7% | -21.4% | -9.1% | -9.8% | 0/5 (fails: profit_factor, annual_return, drawdown, recent, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 14 days so far) |
| earn_exit15 | 943 | 59% | 1.15 | 5.5% | -17.0% | -9.2% | -5.1% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 14 days so far) |
| risk40 | 876 | 59% | 1.39 | 14.0% | -18.0% | -8.4% | -7.2% | 0/5 (fails: profit_factor, recent, pf_second_half, forward: 0 trades / 14 days so far) |
| pullback | 934 | 59% | 1.29 | 10.7% | -18.6% | -9.0% | -9.2% | 0/5 (fails: profit_factor, annual_return, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 14 days so far) |
| death_cross_exit | 880 | 59% | 1.20 | 8.1% | -18.3% | -8.8% | -8.3% | 0/5 (fails: profit_factor, annual_return, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 13 days so far) |
| golden20 | 72 | 58% | 1.54 | 2.1% | -6.9% | -2.9% | -1.2% | 0/5 (fails: enough_trades, annual_return, pf_first_half, walk_forward, not_concentrated, forward: 0 trades / 13 days so far) |
| sma50_exit | 902 | 56% | 1.29 | 10.6% | -17.8% | -8.2% | -8.6% | 0/5 (fails: profit_factor, annual_return, win_rate, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 13 days so far) |
| cap98_tight | 870 | 58% | 1.70 | 20.2% | -14.4% | -7.4% | -2.5% | 0/5 (fails: forward: 0 trades / 9 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

