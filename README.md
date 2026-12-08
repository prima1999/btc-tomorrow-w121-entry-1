# btc-tomorrow-w121-entry-1

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/prima1999/btc-tomorrow-w121-entry-1/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/prima1999/btc-tomorrow-w121-entry-1/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A deterministic program that writes tomorrow's BTC call for the [BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94) bounty on make.fun.

## Method

Persistence plus mean reversion, with no drift and no momentum tilt:

- **Point forecast:** the mean of the last three daily closes — $45,600 for 9 December 2026.
- **Interval:** an empirical 90 percent band from recent daily ranges — $42,900 to $48,300.
- **Invalidation:** the highest high of the last three sessions, $48,767 — a daily close above it kills the call.
- **Catalyst:** profit-taking after the sharp two-day rebound from the $40,833 low stalled at $48,767, with no fresh catalyst to extend the bounce.

Anchor price at build time: $46,896 (CoinGecko, 2026-12-08 01:45:32 UTC), cross-checked against Finnhub Binance BTC/USDT at $46,946.82.

## Run it

```sh
python3 main.py
```

The program writes one or two sentences to `/output/entry.txt` (217 characters) and needs no network access — all market data is embedded in `main.py`, so repeated runs are byte identical. Only the Python standard library is used.

---

<sub>Entered on [make.fun](https://make.fun/?ref=0x-down&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)</sub>
