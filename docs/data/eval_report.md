# Daily eval — 2026-12-30

Rules live: **sma200_exit** since 2026-11-12

**Alerts**

- Account is 10.4% below its peak

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 0 | | | | |
| last 20 trades | 20 | 35% | 0.26 | -6.43% | $-3,219 |
| last 30 days | 7 | 57% | 0.61 | -2.16% | $-285 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 105 | 24% | 0.59 | -1.76% | $-5,877 |

Account $104,503, -10.4% from peak. 30 days: -1.1% vs SPY +0.5%. Since current rules: -2.4% vs SPY -3.7%.

Stop exits (last 10): filled -0.1% vs their stop on average, median -0.1%, worst -0.8% (MAR), 0 gapped more than 2%. Stop known from the filled order for 10 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live -1.1% vs backtest of the same rules +0.1%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 826 | 59% | 1.35 | 13.2% | -17.6% | -9.5% | -0.1% | |
| be3 | 966 | 65% | 1.19 | 6.2% | -17.9% | -8.8% | -1.3% | 0/5 (fails: profit_factor, annual_return, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 35 days so far) |
| trail20 | 898 | 60% | 1.27 | 9.6% | -18.3% | -9.0% | +1.5% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 35 days so far) |
| spy3 | 590 | 63% | 1.58 | 16.0% | -17.7% | -8.0% | +0.3% | 0/5 (fails: pf_second_half, forward: 0 trades / 35 days so far) |
| spy1 | 1030 | 58% | 1.28 | 10.8% | -20.0% | -10.4% | -4.7% | 0/5 (fails: profit_factor, annual_return, drawdown, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 35 days so far) |
| earn_exit15 | 875 | 59% | 1.38 | 14.2% | -17.0% | -9.2% | +1.8% | 0/5 (fails: profit_factor, pf_second_half, forward: 0 trades / 35 days so far) |
| risk40 | 822 | 59% | 1.44 | 14.7% | -17.7% | -9.5% | +0.3% | 0/5 (fails: profit_factor, forward: 0 trades / 35 days so far) |
| pullback | 854 | 59% | 1.46 | 17.0% | -18.2% | -9.4% | +0.5% | 0/5 (fails: walk_forward, forward: 0 trades / 35 days so far) |
| death_cross_exit | 825 | 59% | 1.34 | 12.6% | -17.6% | -9.5% | -0.1% | 0/5 (fails: profit_factor, pf_first_half, pf_second_half, not_concentrated, forward: 0 trades / 34 days so far) |
| golden20 | 67 | 58% | 1.99 | 3.6% | -4.0% | -2.1% | -2.4% | 0/5 (fails: enough_trades, annual_return, recent, walk_forward, not_concentrated, forward: 0 trades / 34 days so far) |
| sma50_exit | 842 | 57% | 1.39 | 15.1% | -17.6% | -8.6% | +0.9% | 0/5 (fails: profit_factor, win_rate, pf_second_half, walk_forward, forward: 0 trades / 34 days so far) |
| cap98_tight | 871 | 59% | 1.71 | 17.9% | -15.7% | -8.6% | -5.9% | 0/5 (fails: recent, pf_first_half, walk_forward, forward: 0 trades / 30 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

