# Daily eval — 2026-12-22

Rules live: **sma200_exit** since 2026-11-12

**Alerts**

- Account is 10.8% below its peak

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 0 | | | | |
| last 20 trades | 20 | 35% | 0.26 | -6.43% | $-3,219 |
| last 30 days | 10 | 50% | 0.29 | -4.75% | $-1,148 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 105 | 24% | 0.59 | -1.76% | $-5,877 |

Account $104,053, -10.8% from peak. 30 days: -1.0% vs SPY +6.0%. Since current rules: -2.8% vs SPY -3.8%.

Stop exits (last 10): filled -0.1% vs their stop on average, median -0.1%, worst -0.8% (MAR), 0 gapped more than 2%. Stop known from the filled order for 10 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live -1.0% vs backtest of the same rules +0.1%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 834 | 57% | 1.32 | 11.6% | -17.9% | -9.5% | -2.4% | |
| be3 | 955 | 64% | 1.30 | 10.4% | -17.6% | -8.5% | -2.4% | 0/5 (fails: profit_factor, recent, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 30 days so far) |
| trail20 | 903 | 58% | 1.26 | 9.0% | -18.5% | -8.3% | -0.7% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 30 days so far) |
| spy3 | 594 | 61% | 1.58 | 15.8% | -17.5% | -7.1% | -0.1% | 0/5 (fails: pf_second_half, forward: 0 trades / 30 days so far) |
| spy1 | 1069 | 57% | 1.11 | 4.6% | -20.1% | -9.9% | -5.6% | 0/5 (fails: profit_factor, annual_return, drawdown, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 30 days so far) |
| earn_exit15 | 888 | 59% | 1.32 | 12.3% | -17.8% | -8.6% | -0.4% | 0/5 (fails: profit_factor, pf_second_half, forward: 0 trades / 30 days so far) |
| risk40 | 834 | 58% | 1.40 | 13.5% | -17.9% | -8.8% | -2.1% | 0/5 (fails: profit_factor, forward: 0 trades / 30 days so far) |
| pullback | 871 | 57% | 1.38 | 13.7% | -18.1% | -9.3% | -2.3% | 0/5 (fails: profit_factor, forward: 0 trades / 30 days so far) |
| death_cross_exit | 835 | 57% | 1.28 | 10.5% | -17.8% | -9.5% | -2.5% | 0/5 (fails: profit_factor, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 29 days so far) |
| golden20 | 73 | 52% | 1.72 | 3.2% | -6.6% | -2.9% | -2.5% | 0/5 (fails: enough_trades, annual_return, win_rate, recent, walk_forward, not_concentrated, forward: 0 trades / 29 days so far) |
| sma50_exit | 862 | 55% | 1.34 | 12.3% | -17.9% | -8.6% | -1.8% | 0/5 (fails: profit_factor, pf_second_half, walk_forward, forward: 0 trades / 29 days so far) |
| cap98_tight | 881 | 58% | 1.57 | 16.1% | -16.0% | -8.1% | -7.2% | 0/5 (fails: recent, pf_first_half, walk_forward, forward: 0 trades / 25 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

