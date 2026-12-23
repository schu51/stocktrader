# Daily eval — 2026-12-23

Rules live: **sma200_exit** since 2026-11-12

**Alerts**

- Account is 10.6% below its peak

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 0 | | | | |
| last 20 trades | 20 | 35% | 0.26 | -6.43% | $-3,219 |
| last 30 days | 10 | 50% | 0.29 | -4.75% | $-1,148 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 105 | 24% | 0.59 | -1.76% | $-5,877 |

Account $104,186, -10.6% from peak. 30 days: -0.9% vs SPY +6.8%. Since current rules: -2.7% vs SPY -3.0%.

Stop exits (last 10): filled -0.1% vs their stop on average, median -0.1%, worst -0.8% (MAR), 0 gapped more than 2%. Stop known from the filled order for 10 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live -0.9% vs backtest of the same rules +0.1%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 828 | 57% | 1.38 | 14.0% | -18.0% | -9.7% | -3.7% | |
| be3 | 949 | 64% | 1.28 | 9.7% | -17.8% | -8.6% | -3.6% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 31 days so far) |
| trail20 | 902 | 58% | 1.28 | 10.2% | -17.7% | -8.2% | -1.7% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 31 days so far) |
| spy3 | 595 | 61% | 1.53 | 14.0% | -17.4% | -7.2% | -1.4% | 0/5 (fails: pf_second_half, forward: 0 trades / 31 days so far) |
| spy1 | 1041 | 56% | 1.22 | 9.1% | -20.6% | -10.1% | -6.2% | 0/5 (fails: profit_factor, annual_return, drawdown, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 31 days so far) |
| earn_exit15 | 885 | 58% | 1.32 | 12.2% | -17.6% | -8.8% | -1.4% | 0/5 (fails: profit_factor, pf_second_half, not_concentrated, forward: 0 trades / 31 days so far) |
| risk40 | 837 | 58% | 1.42 | 14.4% | -17.9% | -8.9% | -3.6% | 0/5 (fails: profit_factor, pf_second_half, walk_forward, forward: 0 trades / 31 days so far) |
| pullback | 881 | 57% | 1.29 | 10.9% | -18.1% | -9.8% | -4.0% | 0/5 (fails: profit_factor, annual_return, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 31 days so far) |
| death_cross_exit | 828 | 57% | 1.38 | 13.8% | -18.0% | -9.7% | -3.7% | 0/5 (fails: profit_factor, recent, pf_first_half, forward: 0 trades / 30 days so far) |
| golden20 | 73 | 52% | 1.72 | 3.2% | -6.3% | -2.9% | -2.6% | 0/5 (fails: enough_trades, annual_return, win_rate, walk_forward, not_concentrated, forward: 0 trades / 30 days so far) |
| sma50_exit | 865 | 56% | 1.38 | 13.0% | -17.8% | -8.6% | -2.7% | 0/5 (fails: profit_factor, pf_second_half, walk_forward, forward: 0 trades / 30 days so far) |
| cap98_tight | 880 | 58% | 1.57 | 15.2% | -16.4% | -8.0% | -9.9% | 0/5 (fails: recent, pf_first_half, walk_forward, forward: 0 trades / 26 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

