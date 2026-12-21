# Daily eval — 2026-12-21

Rules live: **sma200_exit** since 2026-11-12

**Alerts**

- Account is 10.7% below its peak

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 0 | | | | |
| last 20 trades | 20 | 35% | 0.26 | -6.43% | $-3,219 |
| last 30 days | 10 | 50% | 0.29 | -4.75% | $-1,148 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 105 | 24% | 0.59 | -1.76% | $-5,877 |

Account $104,150, -10.7% from peak. 30 days: -0.9% vs SPY +6.4%. Since current rules: -2.7% vs SPY -3.4%.

Stop exits (last 10): filled -0.1% vs their stop on average, median -0.1%, worst -0.8% (MAR), 0 gapped more than 2%. Stop known from the filled order for 10 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live -0.9% vs backtest of the same rules +0.1%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 833 | 58% | 1.37 | 12.8% | -18.7% | -9.2% | -2.4% | |
| be3 | 954 | 64% | 1.31 | 10.7% | -17.5% | -8.4% | -2.4% | 0/5 (fails: profit_factor, annual_return, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 29 days so far) |
| trail20 | 904 | 59% | 1.26 | 9.5% | -17.4% | -8.0% | -1.0% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 29 days so far) |
| spy3 | 600 | 61% | 1.55 | 14.8% | -17.4% | -7.2% | -0.0% | 0/5 (fails: pf_second_half, forward: 0 trades / 29 days so far) |
| spy1 | 1050 | 57% | 1.18 | 7.2% | -20.6% | -9.7% | -5.5% | 0/5 (fails: profit_factor, annual_return, drawdown, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 29 days so far) |
| earn_exit15 | 892 | 59% | 1.26 | 9.8% | -17.8% | -8.6% | -0.5% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 29 days so far) |
| risk40 | 841 | 58% | 1.41 | 14.3% | -17.9% | -8.6% | -2.2% | 0/5 (fails: profit_factor, walk_forward, forward: 0 trades / 29 days so far) |
| pullback | 887 | 57% | 1.32 | 11.8% | -18.0% | -9.7% | -2.5% | 0/5 (fails: profit_factor, recent, pf_first_half, not_concentrated, forward: 0 trades / 29 days so far) |
| death_cross_exit | 832 | 58% | 1.36 | 12.7% | -18.7% | -9.2% | -2.4% | 0/5 (fails: profit_factor, recent, pf_first_half, pf_second_half, not_concentrated, forward: 0 trades / 28 days so far) |
| golden20 | 73 | 53% | 1.74 | 3.3% | -6.7% | -2.9% | -2.5% | 0/5 (fails: enough_trades, annual_return, win_rate, recent, not_concentrated, forward: 0 trades / 28 days so far) |
| sma50_exit | 868 | 56% | 1.34 | 12.3% | -18.0% | -8.6% | -2.0% | 0/5 (fails: profit_factor, pf_second_half, walk_forward, forward: 0 trades / 28 days so far) |
| cap98_tight | 879 | 58% | 1.59 | 16.2% | -15.7% | -8.2% | -8.2% | 0/5 (fails: recent, pf_first_half, walk_forward, forward: 0 trades / 24 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

