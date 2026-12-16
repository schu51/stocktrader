# Daily eval — 2026-12-16

Rules live: **sma200_exit** since 2026-11-12

**Alerts**

- Account is 11.6% below its peak

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 1 | 0% | 0.0 | -7.49% | $-159 |
| last 20 trades | 20 | 35% | 0.26 | -6.43% | $-3,219 |
| last 30 days | 14 | 50% | 0.5 | -3.56% | $-1,123 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 105 | 24% | 0.59 | -1.76% | $-5,877 |

Account $103,017, -11.6% from peak. 30 days: -3.7% vs SPY -7.7%. Since current rules: -3.8% vs SPY -8.4%.

Stop exits (last 10): filled -0.1% vs their stop on average, median -0.1%, worst -0.8% (MAR), 0 gapped more than 2%. Stop known from the filled order for 10 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live -3.7% vs backtest of the same rules +0.0%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 841 | 59% | 1.31 | 10.6% | -18.9% | -8.8% | -1.1% | |
| be3 | 955 | 64% | 1.21 | 7.5% | -17.9% | -8.2% | -2.4% | 0/5 (fails: profit_factor, annual_return, recent, pf_first_half, walk_forward, not_concentrated, forward: 0 trades / 26 days so far) |
| trail20 | 907 | 59% | 1.21 | 7.5% | -18.1% | -8.2% | +0.3% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 26 days so far) |
| spy3 | 616 | 61% | 1.40 | 10.1% | -17.3% | -6.9% | +0.3% | 0/5 (fails: profit_factor, pf_second_half, forward: 0 trades / 26 days so far) |
| spy1 | 1029 | 57% | 1.24 | 8.9% | -20.4% | -9.3% | -5.1% | 0/5 (fails: profit_factor, drawdown, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 26 days so far) |
| earn_exit15 | 897 | 58% | 1.28 | 10.2% | -17.1% | -8.5% | -0.4% | 0/5 (fails: profit_factor, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 26 days so far) |
| risk40 | 841 | 58% | 1.29 | 9.7% | -17.9% | -8.6% | -1.6% | 0/5 (fails: profit_factor, recent, pf_first_half, pf_second_half, walk_forward, forward: 0 trades / 26 days so far) |
| pullback | 885 | 58% | 1.33 | 11.8% | -19.4% | -9.3% | -2.9% | 0/5 (fails: profit_factor, recent, pf_first_half, walk_forward, forward: 0 trades / 26 days so far) |
| death_cross_exit | 840 | 58% | 1.30 | 10.2% | -18.8% | -8.9% | -1.1% | 0/5 (fails: profit_factor, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 25 days so far) |
| golden20 | 77 | 53% | 1.55 | 2.5% | -7.2% | -3.1% | -2.2% | 0/5 (fails: enough_trades, annual_return, win_rate, recent, pf_first_half, walk_forward, not_concentrated, forward: 0 trades / 25 days so far) |
| sma50_exit | 873 | 56% | 1.34 | 12.1% | -17.9% | -8.0% | -1.6% | 0/5 (fails: profit_factor, win_rate, recent, forward: 0 trades / 25 days so far) |
| cap98_tight | 865 | 59% | 1.73 | 19.7% | -15.5% | -7.7% | -6.5% | 0/5 (fails: recent, forward: 0 trades / 21 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

