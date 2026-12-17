# Crypto journal (Revolut X, high-risk breakout system)

Not financial advice. Many of these trades lose money. Results are shown as % and multiples only (no EUR amounts or coin quantities; this repo is public).

**The 3 rules**
1. **Entry:** buy when the last completed daily close (UTC) is above the highest high of the 20 daily candles before it.
2. **Size and stop from ATR:** ATR = 20-day Average True Range. Stop = entry - 2 x ATR. Size = risk per trade / (2 x ATR as % of price), risk EUR 5, capped at EUR 50 per trade. Skip if below the pair's minimum order size.
3. **Exit:** sell everything when the daily close is below the lowest low of the previous 10 daily candles, or when the 2-ATR stop is hit, whichever comes first. No fixed profit targets.

Universe filter: EUR pair on Revolut X, spread <= 0.5%, >= EUR 100k traded in 24h. Spot buy only. Max 3 open trades, max 1 new idea per day.

## Trades

| Date | Pair | Signal | Entry | ATR stop | 10-day-low exit level | Status | Result |
|---|---|---|---|---|---|---|---|

## Running stats

| Trades closed | Winners | Best result | Average result | Total result (% of money put in) |
|---|---|---|---|---|
| 0 | 0 | - | - | - |

## Daily scan log

- 2026-12-09: No breakout. 11 coins passed the liquidity filter (BTC, ETH, SOL, XRP, DOGE, PEPE, SUI, NEAR, ENA, AAVE, HYPE); all closed 2026-12-08 below their prior 20-day high after the 3-5 Dec sell-off. Closest: PEPE/EUR (20-day high 0.0000036784, ~1.07 ATR away, ATR ~9.6%), ENA/EUR (20-day high 0.1051, ~1.18 ATR away, ATR ~10.5%). BTC above its 10-day low (37750). No open trades.
- 2026-12-10: No breakout. 13 coins passed the liquidity filter (BTC, ETH, SOL, XRP, DOGE, PEPE, SUI, NEAR, AAVE, HYPE, ADA, XLM, LINK; ENA dropped below the 24h volume floor). All closed 2026-12-09 below their prior 20-day high. Near breakout: PEPE/EUR (20-day high 0.0000035339, ~0.66 ATR / 6.2% above the ask, ATR ~9.4%). Next closest: HYPE/EUR (66.00, ~1.4 ATR), AAVE/EUR (97.186, ~1.6 ATR) - outside the 1-ATR watch zone. BTC above its 10-day low (37750). No open trades, no Revolut X orders in the last 7 days.
- 2026-12-11: No breakout. 9 coins passed the liquidity filter (BTC, ETH, SOL, XRP, LINK, PEPE, NEAR, HYPE, SUI; ADA, DOGE, AAVE, XLM, ENA below the 24h volume floor). All closed 2026-12-10 below their prior 20-day high (market down 1-7% on the day). Near breakout: PEPE/EUR (20-day high 0.0000035339, ~0.74 ATR / 6.8% above the ask, ATR ~9.1%). Next closest HYPE/EUR (66.00, ~2.3 ATR) - outside the watch zone. BTC above its 10-day low (37750). No open trades, no Revolut X orders in the last 7 days; no EUR cash in Revolut X yet (top-up needed before the first trade).
- 2026-12-12: No breakout. 13 coins passed the liquidity filter (BTC, ETH, SOL, XRP, LINK, PEPE, SUI, NEAR, HYPE, ALGO, XLM, AVAX, LTC; USDC excluded as a stablecoin). All closed 2026-12-11 below their prior 20-day high. LTC/EUR jumped ~7% on 11 Dec but is still well under its 20-day high (41.64). Near breakout: PEPE/EUR (20-day high 0.0000035339, ~0.58 ATR / 5.2% above the ask, ATR ~9.0%). Next closest XLM/EUR (0.126259, ~1.5 ATR) - outside the watch zone. BTC above its 10-day low (37750). No open trades, no Revolut X orders in the last 7 days; still no EUR cash in Revolut X. Fee: 0.09% taker, 0% maker.
- 2026-12-13: No breakout. 10 coins passed the liquidity filter (BTC, ETH, SOL, XRP, NEAR, PEPE, STRK, DOGE, HYPE, LINK; USDC excluded as a stablecoin). All closed 2026-12-12 below their prior 20-day high. Near breakout: PEPE/EUR (20-day high 0.0000035339, ~0.63 ATR / 5.7% above the ask, ATR ~9.05%). Next closest HYPE/EUR (66.00, ~2.0 ATR) - outside the watch zone. BTC above its 10-day low (37750). No open trades, no Revolut X orders in the last 7 days; still no EUR cash in Revolut X. Fee: 0.09% taker, 0% maker.
- 2026-12-14: No breakout. 7 coins passed the liquidity filter (BTC, ETH, SOL, XRP, DOGE, PEPE, ADA; STRK failed the spread test at 0.55%, USDC excluded as a stablecoin). All closed 2026-12-13 below their prior 20-day high. Near breakout: PEPE/EUR (20-day high 0.0000035339, ~0.66 ATR / 5.7% above the ask, ATR ~8.6%). All other coins more than 1 ATR below their 20-day high. BTC above its 10-day low (37750). No open trades, no Revolut X orders in the last 7 days; still no EUR cash in Revolut X. Fee: 0.09% taker, 0% maker.
- 2026-12-15: No breakout. 12 coins passed the liquidity filter (BTC, ETH, SOL, XRP, DOGE, ADA, PEPE, NEAR, HYPE, SUI, SPX, INJ; STRK failed the spread test at 0.96%, USDC excluded as a stablecoin). All closed 2026-12-14 below their prior 20-day high (market down 2-8% on 14 Dec). Near breakout: PEPE/EUR (20-day high 0.0000035339, ~0.85 ATR / 7.4% above the ask, ATR ~8.65%). Next closest HYPE/EUR (66.00, ~2.1 ATR) - outside the watch zone. BTC above its 10-day low (37750). No open trades, no Revolut X orders in the last 7 days; still no EUR cash in Revolut X. Fee: 0.09% taker, 0% maker.
- 2026-12-16: No breakout. 12 coins passed the liquidity filter (BTC, ETH, SOL, XRP, ALGO, NEAR, SUI, PEPE, ADA, HYPE, STRK, VVV; USDC excluded as a stablecoin). All closed 2026-12-15 below their prior 20-day high. Near breakout: PEPE/EUR (20-day high 0.0000035339, ~0.75 ATR / 6.4% above the ask, ATR ~8.7%). Next closest HYPE/EUR (66.00, ~1.5 ATR) and VVV/EUR (27.904, ~2.1 ATR, +13% today) - outside the watch zone. BTC above its 10-day low (37750). No open trades, no Revolut X orders in the last 7 days; still no EUR cash in Revolut X (only SHIB/PRIME dust). Fee: 0.09% taker, 0% maker.
- 2026-12-17: No breakout. 8 coins passed the liquidity filter (BTC, ETH, SOL, XRP, DOGE, ADA, PEPE, HYPE; STRK failed the spread test at 0.53%, USDC excluded as a stablecoin). All closed 2026-12-16 below their prior 20-day high. Near breakout: PEPE/EUR (20-day high 0.0000035339; 16 Dec close 0.46 ATR below it, ATR ~8.3%; trading ~0.34 ATR ABOVE it intraday on 17 Dec, so a close above 0.0000035339 tonight would be a Rule 1 signal for tomorrow) and HYPE/EUR (20-day high 66.00, ~0.99 ATR above the ask, ATR ~7.3%). BTC above its 10-day low (39595). No open trades, no Revolut X orders or transactions in the last 7 days; still no EUR cash in Revolut X (only SHIB/PRIME dust). Fee: 0.09% taker, 0% maker.
