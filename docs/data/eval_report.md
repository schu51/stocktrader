# Daily eval — 2026-12-29

Rules live: **sma200_exit** since 2026-11-12

**Alerts**

- Account is 10.7% below its peak

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 0 | | | | |
| last 20 trades | 20 | 35% | 0.26 | -6.43% | $-3,219 |
| last 30 days | 7 | 57% | 0.61 | -2.16% | $-285 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 105 | 24% | 0.59 | -1.76% | $-5,877 |

Account $104,154, -10.7% from peak. 30 days: -1.4% vs SPY +1.4%. Since current rules: -2.7% vs SPY -2.8%.

Stop exits (last 10): filled -0.1% vs their stop on average, median -0.1%, worst -0.8% (MAR), 0 gapped more than 2%. Stop known from the filled order for 10 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live -1.4% vs backtest of the same rules +0.1%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 823 | 59% | 1.35 | 12.3% | -18.9% | -9.4% | +0.8% | |
| be3 | 974 | 65% | 1.23 | 7.6% | -18.1% | -8.8% | -0.8% | 0/5 (fails: profit_factor, annual_return, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 34 days so far) |
| trail20 | 898 | 60% | 1.24 | 9.0% | -17.3% | -9.1% | +2.1% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 34 days so far) |
| spy3 | 586 | 63% | 1.50 | 13.5% | -17.7% | -8.0% | +0.9% | 0/5 (fails: pf_second_half, forward: 0 trades / 34 days so far) |
| spy1 | 1012 | 58% | 1.29 | 11.4% | -20.7% | -9.8% | -4.1% | 0/5 (fails: profit_factor, drawdown, recent, pf_first_half, walk_forward, not_concentrated, forward: 0 trades / 34 days so far) |
| earn_exit15 | 876 | 59% | 1.35 | 13.1% | -16.9% | -9.4% | +2.5% | 0/5 (fails: profit_factor, pf_first_half, pf_second_half, forward: 0 trades / 34 days so far) |
| risk40 | 824 | 59% | 1.43 | 14.9% | -17.2% | -8.7% | +1.3% | 0/5 (fails: profit_factor, forward: 0 trades / 34 days so far) |
| pullback | 862 | 58% | 1.36 | 13.5% | -17.9% | -10.1% | +1.4% | 0/5 (fails: profit_factor, pf_first_half, walk_forward, forward: 0 trades / 34 days so far) |
| death_cross_exit | 820 | 59% | 1.40 | 13.6% | -18.9% | -9.4% | +0.8% | 0/5 (fails: profit_factor, recent, pf_first_half, forward: 0 trades / 33 days so far) |
| golden20 | 70 | 54% | 1.74 | 3.1% | -5.1% | -2.5% | -1.7% | 0/5 (fails: enough_trades, annual_return, win_rate, recent, pf_first_half, walk_forward, not_concentrated, forward: 0 trades / 33 days so far) |
| sma50_exit | 844 | 57% | 1.36 | 13.4% | -17.4% | -9.2% | +1.9% | 0/5 (fails: profit_factor, win_rate, pf_second_half, forward: 0 trades / 33 days so far) |
| cap98_tight | 876 | 60% | 1.65 | 16.6% | -16.7% | -8.8% | -3.9% | 0/5 (fails: recent, pf_first_half, walk_forward, forward: 0 trades / 29 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

