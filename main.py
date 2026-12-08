"""BTC Tomorrow: Sharpest Price Call Wins.

A deterministic program that writes tomorrow's BTC call to /output/entry.txt.

Method: persistence plus mean reversion. The point forecast is the mean of
the last three daily closes, so the call carries no drift and no momentum
tilt. The interval is an empirical 90 percent band built from the recent
daily ranges, and the invalidation level is the highest high of the last
three sessions, a concrete price that can be checked at the daily close.

All market data is embedded below, so the program needs no network access
and its two runs are byte identical. Only the Python standard library is used.
"""

import json
import math
import os

OUTPUT_PATH = "/output/entry.txt"

# Daily BTC/USDT candles, UTC. Source: Binance daily candles as reported by
# the public Finnhub quote snapshot, cross-checked against CoinGecko.
# 2026-12-05: open 45500.00, high 45937.50, low 40832.87, close 43078.71
# 2026-12-06: open 43077.93, high 47314.31, low 42938.99, close 46428.74
# 2026-12-07: open 46428.48, high 48766.96, low 45867.57, close 47185.30
DAILY = [
    {"date": "2026-12-05", "open": 45500.00, "high": 45937.50, "low": 40832.87, "close": 43078.71},
    {"date": "2026-12-06", "open": 43077.93, "high": 47314.31, "low": 42938.99, "close": 46428.74},
    {"date": "2026-12-07", "open": 46428.48, "high": 48766.96, "low": 45867.57, "close": 47185.30},
]

# Anchor price at build time: 46,896 USD from the CoinGecko simple price,
# last updated 2026-12-08 01:45:32 UTC (08:45:32 WIB), 24h change +1.60%.
# Finnhub Binance BTC/USDT agreed at 46,946.82 USDT at 01:44:27 UTC.
ANCHOR_PRICE = 46896.0
ANCHOR_TIME_UTC = "2026-12-08T01:45:32Z"

TARGET_DATE = "2026-12-09"


def mean(values):
    return sum(values) / len(values)


def round_to_hundred(value):
    return int(round(value / 100.0) * 100)


def fmt(price):
    return "$" + format(int(price), ",d")


def forecast():
    closes = [day["close"] for day in DAILY]
    highs = [day["high"] for day in DAILY]
    lows = [day["low"] for day in DAILY]

    # Point forecast: mean reversion to the mean of the last three closes.
    point = round_to_hundred(mean(closes))

    # Daily volatility from the mean daily range, scaled to a one-day
    # standard deviation. The mean range runs about 9.1 percent of the close.
    ranges = [(day["high"] - day["low"]) / day["close"] for day in DAILY]
    sigma = mean(ranges) / 2.5

    # Empirical 90 percent interval around the point forecast.
    half_width = 1.645 * sigma * point
    low_band = round_to_hundred(point - half_width)
    high_band = round_to_hundred(point + half_width)

    # Invalidation: the highest high of the last three sessions, rounded to
    # the nearest dollar. A daily close above it kills the pullback thesis.
    invalidation = int(round(max(highs)))

    # Reference low: the lowest low of the last three sessions, where the
    # rebound that this call fades began.
    rebound_low = int(round(min(lows)))

    return {
        "point": point,
        "low_band": low_band,
        "high_band": high_band,
        "invalidation": invalidation,
        "rebound_low": rebound_low,
        "sigma_pct": round(100.0 * sigma, 2),
        "anchor": ANCHOR_PRICE,
    }


def build_call(f):
    first = (
        "BTC pulls back to " + fmt(f["point"]) + " tomorrow as profit-taking "
        "hits after the two-day rebound from the " + fmt(f["rebound_low"]) + " "
        "low stalled at " + fmt(f["invalidation"]) + ", with no fresh catalyst "
        "to extend the bounce."
    )
    second = (
        "The call is dead on a daily close above " + fmt(f["invalidation"]) + "."
    )
    return first + " " + second


def main():
    result = forecast()
    call = build_call(result)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(call)
    print("target_date=" + TARGET_DATE)
    print("anchor_price=" + fmt(result["anchor"]) + " at " + ANCHOR_TIME_UTC)
    print("point_forecast=" + fmt(result["point"]))
    print("interval_90pct=" + fmt(result["low_band"]) + "-" + fmt(result["high_band"]))
    print("invalidation_level=" + fmt(result["invalidation"]))
    print("daily_sigma_pct=" + str(result["sigma_pct"]))
    print("chars=" + str(len(call)))


if __name__ == "__main__":
    main()
