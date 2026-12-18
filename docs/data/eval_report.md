# Daily eval — 2026-12-18

Rules live: **sma200_exit** since 2026-11-12

**Alerts**

- Account is 10.7% below its peak

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 0 | | | | |
| last 20 trades | 20 | 35% | 0.26 | -6.43% | $-3,219 |
| last 30 days | 12 | 50% | 0.22 | -6.03% | $-1,748 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 105 | 24% | 0.59 | -1.76% | $-5,877 |

Account $104,142, -10.7% from peak. 30 days: -2.2% vs SPY -0.4%. Since current rules: -2.7% vs SPY -4.0%.

Stop exits (last 10): filled -0.1% vs their stop on average, median -0.1%, worst -0.8% (MAR), 0 gapped more than 2%. Stop known from the filled order for 10 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live -2.2% vs backtest of the same rules +0.1%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 848 | 58% | 1.30 | 10.2% | -19.5% | -9.0% | -0.0% | |
| be3 | 960 | 64% | 1.18 | 6.4% | -17.9% | -8.2% | -1.5% | 0/5 (fails: profit_factor, annual_return, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 28 days so far) |
| trail20 | 908 | 59% | 1.24 | 8.5% | -18.1% | -8.4% | +0.7% | 0/5 (fails: profit_factor, pf_first_half, walk_forward, forward: 0 trades / 28 days so far) |
| spy3 | 618 | 60% | 1.39 | 10.1% | -17.3% | -6.8% | +1.1% | 0/5 (fails: profit_factor, pf_second_half, forward: 0 trades / 28 days so far) |
| spy1 | 1033 | 57% | 1.25 | 9.1% | -20.3% | -9.6% | -4.8% | 0/5 (fails: profit_factor, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 28 days so far) |
| earn_exit15 | 898 | 58% | 1.27 | 10.1% | -17.1% | -8.5% | +0.3% | 0/5 (fails: profit_factor, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 28 days so far) |
| risk40 | 847 | 58% | 1.29 | 9.3% | -18.3% | -8.8% | -0.6% | 0/5 (fails: profit_factor, recent, pf_second_half, walk_forward, forward: 0 trades / 28 days so far) |
| pullback | 883 | 58% | 1.28 | 10.7% | -18.2% | -9.3% | -1.7% | 0/5 (fails: profit_factor, recent, pf_first_half, walk_forward, forward: 0 trades / 28 days so far) |
| death_cross_exit | 848 | 58% | 1.30 | 10.0% | -19.5% | -9.0% | +0.0% | 0/5 (fails: profit_factor, pf_first_half, not_concentrated, forward: 0 trades / 27 days so far) |
| golden20 | 77 | 53% | 1.55 | 2.5% | -7.2% | -3.1% | -2.1% | 0/5 (fails: enough_trades, annual_return, win_rate, recent, pf_first_half, walk_forward, not_concentrated, forward: 0 trades / 27 days so far) |
| sma50_exit | 873 | 56% | 1.34 | 12.1% | -17.9% | -8.0% | -1.2% | 0/5 (fails: profit_factor, win_rate, recent, forward: 0 trades / 27 days so far) |
| cap98_tight | 870 | 59% | 1.72 | 19.2% | -15.5% | -7.8% | -5.4% | 0/5 (fails: recent, walk_forward, forward: 0 trades / 23 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

