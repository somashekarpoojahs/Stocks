# Index options signal study · 2026-12-09

Data: SPY 2010-01-04 to 2026-12-08, QQQ 2010-01-04 to 2026-12-08, IWM 2010-03-31 to 2026-12-08. Buy a ~0.20-delta call (bullish) or put (bearish) at the next open after the signal; model prices from each index's volatility index with skew; 5% spread each way plus commission.

**Multiple** = what $1 of premium turned into on average (1.00x = break-even, 0.50x = lost half). **Edge** = beats 1.0x and beats buying every day, in both 2011-2018 and 2019-now, with 30+ trades.

Model prices, not real quotes: use this as a ranking of signals, not a promise.

## Options expiring 7 days after entry

| Signal | Trades | Avg x (hold) | Avg x (sell at 3x) | Early / late (3x exit) | Worthless % | Hit 2x % | Hit 5x % | Hit 10x % | Edge |
|---|---|---|---|---|---|---|---|---|---|
| rsi14_below_30_call | 99 | 2.07 | 1.61 | 1.73 / 1.49 | 69 | 48 | 21.2 | 11.1 | YES |
| rsi2_below_5_call | 332 | 1.32 | 1.29 | 1.17 / 1.41 | 72 | 37 | 13.9 | 3.9 | YES |
| break_10d_low_below_200d_put | 204 | 1.00 | 1.20 | 1.30 / 1.13 | 78 | 35 | 12.7 | 3.9 | YES |
| break_10d_low_call_rebound | 592 | 1.20 | 1.15 | 1.11 / 1.19 | 74 | 36 | 13.2 | 1.9 | YES |
| 3_red_then_green_call | 604 | 1.14 | 1.10 | 0.96 / 1.24 | 74 | 33 | 10.9 | 2.6 | YES |
| vix_spike_call_rebound | 196 | 1.22 | 1.03 | 1.25 / 0.83 | 76 | 34 | 13.3 | 1.5 |  |
| squeeze_fires_down_put | 115 | 0.47 | 0.94 | 0.68 / 1.33 | 88 | 33 | 7.8 | 0.9 |  |
| supertrend_flip_up | 196 | 0.97 | 0.93 | 0.95 / 0.90 | 73 | 29 | 9.7 | 2.0 |  |
| baseline_every_day_call | 11943 | 0.95 | 0.91 | 0.83 / 0.99 | 78 | 29 | 9.4 | 2.0 |  |
| supertrend_flip_up_above_200d | 166 | 0.94 | 0.90 | 0.99 / 0.81 | 75 | 28 | 9.6 | 2.4 |  |
| break_20d_low_put | 376 | 0.65 | 0.87 | 0.86 / 0.88 | 87 | 28 | 9.3 | 2.4 |  |
| gap_up_call | 2887 | 0.81 | 0.83 | 0.78 / 0.88 | 78 | 28 | 7.7 | 1.5 |  |
| break_10d_low_put | 592 | 0.65 | 0.81 | 0.74 / 0.88 | 86 | 28 | 8.6 | 2.5 |  |
| gap_down_put | 1785 | 0.77 | 0.77 | 0.83 / 0.72 | 86 | 26 | 8.2 | 3.0 |  |
| 3_green_then_red_put | 886 | 0.55 | 0.75 | 0.76 / 0.73 | 87 | 25 | 6.3 | 1.6 |  |
| cheap_options_vix_low_call | 479 | 0.71 | 0.74 | 0.69 / 0.80 | 80 | 24 | 7.3 | 1.7 |  |
| baseline_every_day_put | 11943 | 0.63 | 0.73 | 0.74 / 0.71 | 87 | 25 | 7.1 | 2.0 |  |
| rsi14_above_70_call_momentum | 261 | 0.59 | 0.68 | 0.52 / 0.84 | 85 | 23 | 6.9 | 0.4 |  |
| vix_spike_put_more_fear | 196 | 0.53 | 0.68 | 0.83 / 0.54 | 93 | 21 | 8.2 | 4.1 |  |
| cheap_options_vix_low_put | 479 | 0.50 | 0.66 | 0.63 / 0.69 | 87 | 21 | 5.8 | 1.0 |  |
| squeeze_fires_up_call | 134 | 0.52 | 0.65 | 0.57 / 0.72 | 83 | 21 | 3.7 | 0.7 |  |
| breakout_20d_high | 895 | 0.53 | 0.64 | 0.54 / 0.74 | 83 | 22 | 4.8 | 0.9 |  |
| breakout_20d_high_above_200d | 814 | 0.52 | 0.60 | 0.52 / 0.69 | 83 | 21 | 4.4 | 0.9 |  |
| supertrend_flip_down | 198 | 0.56 | 0.59 | 0.56 / 0.62 | 88 | 23 | 7.6 | 3.0 |  |
| rsi14_above_70_put | 261 | 0.17 | 0.40 | 0.27 / 0.53 | 93 | 14 | 2.7 | 0.4 |  |

## Options expiring 14 days after entry

| Signal | Trades | Avg x (hold) | Avg x (sell at 3x) | Early / late (3x exit) | Worthless % | Hit 2x % | Hit 5x % | Hit 10x % | Edge |
|---|---|---|---|---|---|---|---|---|---|
| rsi14_below_30_call | 99 | 1.59 | 1.50 | 1.37 / 1.62 | 74 | 41 | 20.2 | 7.1 | YES |
| rsi2_below_5_call | 332 | 1.03 | 1.10 | 1.02 / 1.19 | 72 | 34 | 10.8 | 2.1 | YES |
| vix_spike_call_rebound | 196 | 1.24 | 1.06 | 1.35 / 0.79 | 69 | 32 | 9.2 | 2.0 |  |
| supertrend_flip_up | 196 | 0.99 | 1.00 | 0.87 / 1.14 | 74 | 32 | 11.7 | 0.5 |  |
| break_10d_low_call_rebound | 592 | 1.10 | 0.99 | 1.04 / 0.96 | 72 | 33 | 11.0 | 1.5 | YES |
| 3_red_then_green_call | 604 | 1.05 | 0.97 | 0.89 / 1.04 | 75 | 34 | 11.3 | 1.8 | YES |
| break_10d_low_below_200d_put | 204 | 0.50 | 0.93 | 0.98 / 0.90 | 84 | 36 | 10.3 | 2.0 |  |
| supertrend_flip_up_above_200d | 166 | 0.98 | 0.90 | 0.84 / 0.98 | 75 | 28 | 11.4 | 0.6 |  |
| baseline_every_day_call | 11931 | 0.86 | 0.81 | 0.74 / 0.87 | 78 | 29 | 9.2 | 1.4 |  |
| gap_down_put | 1781 | 0.63 | 0.76 | 0.76 / 0.76 | 88 | 28 | 8.6 | 3.4 |  |
| gap_up_call | 2881 | 0.81 | 0.76 | 0.73 / 0.78 | 79 | 28 | 8.2 | 1.2 |  |
| cheap_options_vix_low_put | 479 | 0.63 | 0.73 | 0.67 / 0.79 | 87 | 25 | 7.3 | 1.5 |  |
| squeeze_fires_down_put | 115 | 0.38 | 0.71 | 0.56 / 0.93 | 91 | 32 | 5.2 | 0.9 |  |
| break_20d_low_put | 376 | 0.48 | 0.71 | 0.68 / 0.73 | 88 | 30 | 8.5 | 2.7 |  |
| baseline_every_day_put | 11931 | 0.58 | 0.71 | 0.70 / 0.71 | 88 | 28 | 7.6 | 2.3 |  |
| cheap_options_vix_low_call | 479 | 0.80 | 0.70 | 0.64 / 0.77 | 80 | 27 | 8.8 | 0.8 |  |
| break_10d_low_put | 592 | 0.48 | 0.70 | 0.60 / 0.80 | 88 | 29 | 8.3 | 2.0 |  |
| 3_green_then_red_put | 885 | 0.56 | 0.67 | 0.71 / 0.64 | 87 | 28 | 6.4 | 2.0 |  |
| squeeze_fires_up_call | 134 | 0.55 | 0.64 | 0.54 / 0.74 | 82 | 25 | 6.7 | 0.0 |  |
| breakout_20d_high | 895 | 0.61 | 0.61 | 0.45 / 0.77 | 83 | 24 | 6.3 | 1.2 |  |
| supertrend_flip_down | 198 | 0.50 | 0.61 | 0.59 / 0.63 | 89 | 24 | 7.6 | 2.5 |  |
| vix_spike_put_more_fear | 196 | 0.54 | 0.61 | 0.61 / 0.62 | 90 | 23 | 6.6 | 3.1 |  |
| rsi14_above_70_call_momentum | 261 | 0.57 | 0.60 | 0.45 / 0.76 | 84 | 27 | 5.7 | 1.1 |  |
| breakout_20d_high_above_200d | 814 | 0.56 | 0.55 | 0.44 / 0.67 | 85 | 22 | 5.3 | 1.2 |  |
| rsi14_above_70_put | 261 | 0.26 | 0.50 | 0.34 / 0.65 | 92 | 20 | 3.8 | 0.4 |  |
