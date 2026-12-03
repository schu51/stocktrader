# Daily eval — 2026-12-03

Rules live: **sma200_exit** since 2026-11-12

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 0 | | | | |
| last 20 trades | 20 | 20% | 0.15 | -6.92% | $-3,828 |
| last 30 days | 21 | 19% | 0.14 | -6.88% | $-4,068 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 100 | 22% | 0.58 | -1.76% | $-5,855 |

Account $105,595, -9.4% from peak. 30 days: -2.8% vs SPY -1.7%. Since current rules: -1.4% vs SPY -2.7%.

Stop exits (last 10): filled -2.6% vs their stop on average, median -0.1%, worst -24.6% (VCYT), 1 gapped more than 2%. Stop known from the filled order for 8 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live -2.8% vs backtest of the same rules -0.2%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 869 | 59% | 1.35 | 12.3% | -18.8% | -8.6% | -8.7% | |
| be3 | 1011 | 64% | 1.16 | 5.3% | -18.0% | -8.1% | -5.5% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 17 days so far) |
| trail20 | 944 | 59% | 1.25 | 9.5% | -17.7% | -8.2% | -4.5% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 17 days so far) |
| spy3 | 622 | 63% | 1.47 | 12.2% | -17.3% | -7.4% | -6.7% | 0/5 (fails: pf_second_half, forward: 0 trades / 17 days so far) |
| spy1 | 1074 | 58% | 1.24 | 9.5% | -20.8% | -9.6% | -8.9% | 0/5 (fails: profit_factor, annual_return, drawdown, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 17 days so far) |
| earn_exit15 | 928 | 59% | 1.27 | 10.1% | -17.2% | -8.8% | -6.6% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 17 days so far) |
| risk40 | 876 | 59% | 1.36 | 12.2% | -18.3% | -8.7% | -8.2% | 0/5 (fails: profit_factor, pf_second_half, forward: 0 trades / 17 days so far) |
| pullback | 939 | 59% | 1.28 | 10.7% | -17.7% | -9.2% | -9.7% | 0/5 (fails: profit_factor, recent, pf_first_half, pf_second_half, not_concentrated, forward: 0 trades / 17 days so far) |
| death_cross_exit | 865 | 59% | 1.32 | 11.5% | -18.8% | -8.6% | -8.8% | 0/5 (fails: profit_factor, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 16 days so far) |
| golden20 | 72 | 57% | 1.65 | 2.6% | -6.9% | -2.9% | -1.5% | 0/5 (fails: enough_trades, annual_return, win_rate, pf_first_half, walk_forward, not_concentrated, forward: 0 trades / 16 days so far) |
| sma50_exit | 888 | 57% | 1.27 | 10.2% | -17.5% | -8.1% | -9.4% | 0/5 (fails: profit_factor, annual_return, win_rate, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 16 days so far) |
| cap98_tight | 876 | 59% | 1.59 | 17.3% | -14.6% | -7.8% | -7.5% | 0/5 (fails: forward: 0 trades / 12 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

