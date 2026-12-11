# Daily eval — 2026-12-11

Rules live: **sma200_exit** since 2026-11-12

**Alerts**

- Account is 10.8% below its peak

## Live trades

| window | trades | win rate | profit factor | avg trade | P&L |
|---|---|---|---|---|---|
| closed today | 1 | 100% | – | +0.49% | $18 |
| last 20 trades | 20 | 30% | 0.16 | -6.69% | $-3,622 |
| last 30 days | 11 | 55% | 0.4 | -3.70% | $-1,068 |
| current rules | 1 | 0% | 0.0 | -25.04% | $-709 |
| all time | 102 | 24% | 0.58 | -1.72% | $-5,822 |

Account $103,959, -10.8% from peak. 30 days: -2.0% vs SPY -5.9%. Since current rules: -2.9% vs SPY -7.2%.

Stop exits (last 10): filled -0.2% vs their stop on average, median -0.1%, worst -0.9% (ACN), 0 gapped more than 2%. Stop known from the filled order for 10 of 10; the rest rebuilt from the entry rule.

Tracking (30 days): live -2.0% vs backtest of the same rules +0.0%.

## Tournament (3-year backtest)

| rules | trades | win rate | PF | annual | max DD | worst month | last 6 mo | streak |
|---|---|---|---|---|---|---|---|---|
| **live** | 869 | 58% | 1.32 | 11.3% | -19.1% | -8.5% | +1.3% | |
| be3 | 999 | 64% | 1.14 | 4.8% | -17.6% | -8.2% | -0.4% | 0/5 (fails: profit_factor, annual_return, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 23 days so far) |
| trail20 | 938 | 59% | 1.19 | 7.3% | -17.2% | -8.2% | +2.0% | 0/5 (fails: profit_factor, annual_return, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 23 days so far) |
| spy3 | 638 | 61% | 1.41 | 11.1% | -17.3% | -7.4% | +2.2% | 0/5 (fails: profit_factor, pf_second_half, forward: 0 trades / 23 days so far) |
| spy1 | 1085 | 57% | 1.17 | 7.1% | -20.0% | -9.0% | -2.7% | 0/5 (fails: profit_factor, annual_return, recent, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 23 days so far) |
| earn_exit15 | 933 | 59% | 1.18 | 7.1% | -17.3% | -9.4% | +2.7% | 0/5 (fails: profit_factor, annual_return, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 23 days so far) |
| risk40 | 871 | 58% | 1.35 | 11.8% | -17.4% | -8.2% | +1.8% | 0/5 (fails: profit_factor, forward: 0 trades / 23 days so far) |
| pullback | 914 | 58% | 1.28 | 10.6% | -18.1% | -9.2% | +1.4% | 0/5 (fails: profit_factor, pf_first_half, pf_second_half, walk_forward, not_concentrated, forward: 0 trades / 23 days so far) |
| death_cross_exit | 869 | 58% | 1.31 | 10.9% | -19.1% | -8.4% | +1.2% | 0/5 (fails: profit_factor, recent, pf_first_half, pf_second_half, not_concentrated, forward: 0 trades / 22 days so far) |
| golden20 | 74 | 57% | 1.76 | 3.1% | -6.9% | -2.9% | -1.8% | 0/5 (fails: enough_trades, annual_return, recent, pf_first_half, walk_forward, not_concentrated, forward: 0 trades / 22 days so far) |
| sma50_exit | 890 | 56% | 1.35 | 12.9% | -17.8% | -8.0% | +1.2% | 0/5 (fails: profit_factor, win_rate, recent, forward: 0 trades / 22 days so far) |
| cap98_tight | 886 | 58% | 1.57 | 15.3% | -15.9% | -8.3% | +0.2% | 0/5 (fails: recent, walk_forward, forward: 0 trades / 18 days so far) |

Gates also check: most half-year folds, the edge without the 5 best trades, trades opened since the challenger was added (held-out), and, once all else passes, a +/-10% nudge to each setting.

