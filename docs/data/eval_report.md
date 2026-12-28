# Daily eval — 2026-12-28

Rules live: **sma200_exit** since 2026-11-12

**Alerts**

- Account is 10.6% below its peak

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 0 | | | | |
| last 20 trades | 20 | 35% | 0.26 | -6.43% | $-3,219 |
| last 30 days | 7 | 57% | 0.61 | -2.16% | $-285 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 105 | 24% | 0.59 | -1.76% | $-5,877 |

Account $104,181, -10.6% from peak. 30 days: -1.4% vs SPY +1.7%. Since current rules: -2.7% vs SPY -2.5%.

Stop exits (last 10): filled -0.1% vs their stop on average, median -0.1%, worst -0.8% (MAR), 0 gapped more than 2%. Stop known from the filled order for 10 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live -1.4% vs backtest of the same rules +0.1%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 822 | 58% | 1.29 | 10.6% | -18.0% | -8.9% | +0.8% | |
| be3 | 949 | 64% | 1.15 | 5.1% | -18.0% | -8.1% | -1.2% | 0/5 (fails: profit_factor, annual_return, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 33 days so far) |
| trail20 | 895 | 59% | 1.22 | 8.3% | -18.1% | -8.8% | +2.1% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 33 days so far) |
| spy3 | 586 | 62% | 1.48 | 13.0% | -17.5% | -8.0% | +0.9% | 0/5 (fails: pf_second_half, forward: 0 trades / 33 days so far) |
| spy1 | 1011 | 56% | 1.28 | 10.8% | -20.9% | -9.5% | -3.8% | 0/5 (fails: profit_factor, drawdown, recent, pf_first_half, pf_second_half, walk_forward, forward: 0 trades / 33 days so far) |
| earn_exit15 | 889 | 59% | 1.30 | 11.1% | -17.0% | -9.1% | +2.7% | 0/5 (fails: profit_factor, pf_second_half, forward: 0 trades / 33 days so far) |
| risk40 | 830 | 59% | 1.37 | 12.5% | -18.1% | -8.8% | +1.2% | 0/5 (fails: profit_factor, forward: 0 trades / 33 days so far) |
| pullback | 862 | 58% | 1.35 | 13.2% | -18.0% | -9.8% | +1.4% | 0/5 (fails: profit_factor, walk_forward, forward: 0 trades / 33 days so far) |
| death_cross_exit | 814 | 58% | 1.33 | 12.4% | -18.0% | -8.7% | +0.8% | 0/5 (fails: profit_factor, forward: 0 trades / 32 days so far) |
| golden20 | 70 | 54% | 1.74 | 3.1% | -5.1% | -2.5% | -1.7% | 0/5 (fails: enough_trades, annual_return, win_rate, recent, walk_forward, not_concentrated, forward: 0 trades / 32 days so far) |
| sma50_exit | 852 | 56% | 1.36 | 13.3% | -18.0% | -9.5% | +1.8% | 0/5 (fails: profit_factor, win_rate, pf_second_half, forward: 0 trades / 32 days so far) |
| cap98_tight | 880 | 59% | 1.56 | 14.0% | -16.7% | -8.6% | -5.4% | 0/5 (fails: recent, pf_first_half, walk_forward, forward: 0 trades / 28 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

