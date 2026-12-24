# Daily eval — 2026-12-24

Rules live: **sma200_exit** since 2026-11-12

**Alerts**

- Account is 10.5% below its peak

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 0 | | | | |
| last 20 trades | 20 | 35% | 0.26 | -6.43% | $-3,219 |
| last 30 days | 10 | 50% | 0.29 | -4.75% | $-1,148 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 105 | 24% | 0.59 | -1.76% | $-5,877 |

Account $104,397, -10.5% from peak. 30 days: -0.3% vs SPY +2.8%. Since current rules: -2.5% vs SPY -2.3%.

Stop exits (last 10): filled -0.1% vs their stop on average, median -0.1%, worst -0.8% (MAR), 0 gapped more than 2%. Stop known from the filled order for 10 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live -0.3% vs backtest of the same rules +0.1%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 829 | 57% | 1.38 | 14.0% | -18.0% | -9.7% | -0.7% | |
| be3 | 949 | 64% | 1.28 | 9.7% | -17.8% | -8.6% | -1.7% | 0/5 (fails: profit_factor, annual_return, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 32 days so far) |
| trail20 | 899 | 58% | 1.30 | 10.8% | -17.4% | -8.0% | +1.1% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 32 days so far) |
| spy3 | 595 | 61% | 1.53 | 14.0% | -17.4% | -7.2% | +0.5% | 0/5 (fails: pf_second_half, forward: 0 trades / 32 days so far) |
| spy1 | 1046 | 56% | 1.23 | 9.5% | -20.6% | -10.1% | -4.6% | 0/5 (fails: profit_factor, annual_return, drawdown, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 32 days so far) |
| earn_exit15 | 885 | 58% | 1.32 | 12.2% | -17.6% | -8.8% | +0.7% | 0/5 (fails: profit_factor, pf_second_half, not_concentrated, forward: 0 trades / 32 days so far) |
| risk40 | 840 | 58% | 1.39 | 13.0% | -17.5% | -9.4% | -0.7% | 0/5 (fails: profit_factor, recent, pf_second_half, forward: 0 trades / 32 days so far) |
| pullback | 881 | 57% | 1.29 | 10.9% | -18.1% | -9.8% | -0.8% | 0/5 (fails: profit_factor, annual_return, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 32 days so far) |
| death_cross_exit | 829 | 57% | 1.38 | 13.8% | -18.0% | -9.7% | -0.7% | 0/5 (fails: profit_factor, recent, pf_first_half, forward: 0 trades / 31 days so far) |
| golden20 | 73 | 52% | 1.72 | 3.2% | -6.3% | -2.9% | -1.8% | 0/5 (fails: enough_trades, annual_return, win_rate, recent, walk_forward, not_concentrated, forward: 0 trades / 31 days so far) |
| sma50_exit | 865 | 56% | 1.38 | 13.0% | -17.8% | -8.6% | -0.6% | 0/5 (fails: profit_factor, pf_second_half, walk_forward, forward: 0 trades / 31 days so far) |
| cap98_tight | 880 | 58% | 1.50 | 13.7% | -16.4% | -8.0% | -5.9% | 0/5 (fails: recent, pf_first_half, walk_forward, forward: 0 trades / 27 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

