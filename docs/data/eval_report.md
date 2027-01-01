# Daily eval — 2027-01-01

Rules live: **sma200_exit** since 2026-11-12

**Alerts**

- Account is 10.8% below its peak

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 0 | | | | |
| last 20 trades | 20 | 35% | 0.26 | -6.43% | $-3,219 |
| last 30 days | 5 | 60% | 0.95 | -1.64% | $-23 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 105 | 24% | 0.59 | -1.76% | $-5,877 |

Account $103,965, -10.8% from peak. 30 days: -1.6% vs SPY -1.8%. Since current rules: -2.9% vs SPY -4.5%.

Stop exits (last 10): filled -0.1% vs their stop on average, median -0.1%, worst -0.8% (MAR), 0 gapped more than 2%. Stop known from the filled order for 10 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live -1.6% vs backtest of the same rules +0.1%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 823 | 59% | 1.31 | 11.6% | -17.6% | -9.5% | -0.6% | |
| be3 | 942 | 65% | 1.16 | 5.3% | -18.1% | -8.3% | -1.8% | 0/5 (fails: profit_factor, annual_return, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 36 days so far) |
| trail20 | 889 | 60% | 1.27 | 9.8% | -18.3% | -9.1% | +1.1% | 0/5 (fails: profit_factor, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 36 days so far) |
| spy3 | 589 | 63% | 1.56 | 15.4% | -17.6% | -8.0% | -0.1% | 0/5 (fails: pf_second_half, forward: 0 trades / 36 days so far) |
| spy1 | 1038 | 58% | 1.18 | 6.9% | -20.0% | -10.4% | -5.2% | 0/5 (fails: profit_factor, annual_return, drawdown, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 36 days so far) |
| earn_exit15 | 870 | 59% | 1.37 | 13.8% | -17.0% | -9.2% | +1.6% | 0/5 (fails: profit_factor, forward: 0 trades / 36 days so far) |
| risk40 | 818 | 59% | 1.42 | 14.0% | -17.7% | -9.5% | -0.4% | 0/5 (fails: forward: 0 trades / 36 days so far) |
| pullback | 849 | 59% | 1.44 | 15.8% | -18.2% | -9.4% | -0.0% | 0/5 (fails: walk_forward, forward: 0 trades / 36 days so far) |
| death_cross_exit | 824 | 59% | 1.29 | 10.9% | -17.6% | -9.5% | -0.5% | 0/5 (fails: profit_factor, pf_first_half, pf_second_half, not_concentrated, forward: 0 trades / 35 days so far) |
| golden20 | 67 | 58% | 1.99 | 3.6% | -4.0% | -2.1% | -2.7% | 0/5 (fails: enough_trades, annual_return, recent, walk_forward, not_concentrated, forward: 0 trades / 35 days so far) |
| sma50_exit | 839 | 57% | 1.36 | 14.0% | -17.6% | -8.9% | +0.1% | 0/5 (fails: profit_factor, win_rate, walk_forward, forward: 0 trades / 35 days so far) |
| cap98_tight | 864 | 58% | 1.70 | 18.3% | -16.2% | -8.8% | -7.0% | 0/5 (fails: recent, pf_first_half, walk_forward, forward: 0 trades / 31 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

