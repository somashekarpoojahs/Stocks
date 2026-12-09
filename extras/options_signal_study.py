"""Index options signal study.

Question: which chart signals on SPY / QQQ / IWM would have made money buying a cheap
out-of-the-money option (about delta 0.20), and which only look good on a chart?

Method (daily bars, about 15 years):
  * A signal fires on the close of day t. The option is bought at the next open (day t+1).
  * Calls for bullish signals, puts for bearish ones. Strike = the one with delta ~0.20.
  * Expiry 7 or 14 calendar days after entry.
  * Option prices come from Black-Scholes using the index's own volatility index
    (VIX for SPY, VXN for QQQ, RVX for IWM), with a simple skew: calls at 0.80 x the
    index, puts at 1.05 x (out-of-the-money puts are dearer than calls in real markets).
  * Costs: buy 5% above model price, sell 5% below, plus $0.65 commission per contract.
  * Exits tested: (hold) to expiry, and (3x) sell everything at the first close worth 3x
    or more, else expiry.
  * Baseline: buying the same option every single day, no signal.
A signal only counts as an edge if it beats 1.0x on average and beats the baseline in
both halves of the history (before and after 2019), with at least 30 trades.

These are model prices, not real quotes: treat the results as a ranking, not a promise.
"""
import argparse
import math
import os
import sys
from datetime import date

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from smart_scanner.indicators import supertrend  # noqa: E402

PAIRS = {"SPY": "^VIX", "QQQ": "^VXN", "IWM": "^RVX"}
CALL_SKEW, PUT_SKEW = 0.80, 1.05
SPREAD = 0.05
COMMISSION = 0.0065          # $0.65 per contract, per share of the 100 multiplier
RATE = 0.03
DELTA = 0.20
Z = 0.8416212335729143       # inverse normal of 0.80


def ncdf(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def bs(S, K, T, vol, call):
    if T <= 0:
        return max(S - K, 0.0) if call else max(K - S, 0.0)
    sq = vol * math.sqrt(T)
    d1 = (math.log(S / K) + (RATE + vol * vol / 2) * T) / sq
    d2 = d1 - sq
    if call:
        return S * ncdf(d1) - K * math.exp(-RATE * T) * ncdf(d2)
    return K * math.exp(-RATE * T) * ncdf(-d2) - S * ncdf(-d1)


def strike_for_delta(S, T, vol, call):
    d1 = -Z if call else Z
    k = S * math.exp(-d1 * vol * math.sqrt(T) + (RATE + vol * vol / 2) * T)
    return float(round(k))


def load(period_start):
    import yfinance as yf

    def get(sym):
        d = yf.download(sym, start=period_start, auto_adjust=False, progress=False)
        if isinstance(d.columns, pd.MultiIndex):
            d.columns = d.columns.get_level_values(0)
        return d

    out = {}
    for tk, vix in PAIRS.items():
        px = get(tk)
        df = px[["Open", "High", "Low", "Close"]].rename(columns=str.lower)
        vx = get(vix)
        if len(vx):
            df["vix"] = vx["Close"].reindex(df.index).ffill()
            df.attrs["vol_source"] = vix
        else:
            # No volatility index from Yahoo: scale VIX by this fund's realised volatility vs SPY's.
            spy, vixd = out["SPY"], get("^VIX")["Close"]
            rv = np.log(df.close).diff().rolling(60).std()
            rv_spy = np.log(spy.close).diff().rolling(60).std().reindex(df.index)
            df["vix"] = vixd.reindex(df.index).ffill() * (rv / rv_spy).clip(0.8, 2.0)
            df.attrs["vol_source"] = "VIX x realised-vol ratio"
        out[tk] = df.dropna()
        print(tk, len(out[tk]), out[tk].index[0].date(), out[tk].index[-1].date(), df.attrs["vol_source"])
    return out


def rsi(close, n):
    d = close.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return 100 - 100 / (1 + up / dn)


def atr(df, n):
    pc = df.close.shift(1)
    tr = pd.concat([df.high - df.low, (df.high - pc).abs(), (df.low - pc).abs()], axis=1).max(axis=1)
    return tr.rolling(n).mean()


def first(cond):
    cond = cond.fillna(False).astype(bool)
    return cond & ~cond.shift(1, fill_value=False)


def signals(df):
    c, o = df.close, df.open
    sma200 = c.rolling(200).mean()
    sma20 = c.rolling(20).mean()
    hi20 = df.high.rolling(20).max().shift(1)
    lo10 = df.low.rolling(10).min().shift(1)
    lo20 = df.low.rolling(20).min().shift(1)
    _, sdir = supertrend(df, 7, 3.0)
    up, down = c > c.shift(1), c < c.shift(1)
    r14, r2 = rsi(c, 14), rsi(c, 2)
    sd = c.rolling(20).std()
    a20 = atr(df, 20)
    squeeze_on = (sma20 + 2 * sd < sma20 + 1.5 * a20) & (sma20 - 2 * sd > sma20 - 1.5 * a20)
    fired = squeeze_on.shift(1, fill_value=False) & ~squeeze_on
    vpct = df.vix.rolling(252).rank(pct=True)
    vspike = df.vix > 1.3 * df.vix.rolling(20).mean()

    S = {}
    S["breakout_20d_high"] = (first(c > hi20), True)
    S["breakout_20d_high_above_200d"] = (first(c > hi20) & (c > sma200), True)
    S["break_10d_low_put"] = (first(c < lo10), False)
    S["break_10d_low_call_rebound"] = (first(c < lo10), True)
    S["break_20d_low_put"] = (first(c < lo20), False)
    S["break_10d_low_below_200d_put"] = (first(c < lo10) & (c < sma200), False)
    S["supertrend_flip_up"] = ((sdir == 1) & (sdir.shift(1) == -1), True)
    S["supertrend_flip_down"] = ((sdir == -1) & (sdir.shift(1) == 1), False)
    S["supertrend_flip_up_above_200d"] = ((sdir == 1) & (sdir.shift(1) == -1) & (c > sma200), True)
    S["3_red_then_green_call"] = (down.shift(1) & down.shift(2) & down.shift(3) & up, True)
    S["3_green_then_red_put"] = (up.shift(1) & up.shift(2) & up.shift(3) & down, False)
    S["rsi14_below_30_call"] = (first(r14 < 30), True)
    S["rsi14_above_70_put"] = (first(r14 > 70), False)
    S["rsi14_above_70_call_momentum"] = (first(r14 > 70), True)
    S["rsi2_below_5_call"] = (first(r2 < 5), True)
    S["squeeze_fires_up_call"] = (fired & (c > sma20), True)
    S["squeeze_fires_down_put"] = (fired & (c < sma20), False)
    S["gap_up_call"] = (o > df.high.shift(1), True)
    S["gap_down_put"] = (o < df.low.shift(1), False)
    S["cheap_options_vix_low_call"] = (first(vpct < 0.2), True)
    S["cheap_options_vix_low_put"] = (first(vpct < 0.2), False)
    S["vix_spike_call_rebound"] = (first(vspike), True)
    S["vix_spike_put_more_fear"] = (first(vspike), False)
    S["baseline_every_day_call"] = (pd.Series(True, index=df.index), True)
    S["baseline_every_day_put"] = (pd.Series(True, index=df.index), False)
    return S


def simulate(df, i, call, days):
    """Buy at the open of bar i+1. Returns (multiple held to expiry, multiple with 3x exit, max multiple)."""
    if i + 1 >= len(df):
        return None
    idx = df.index
    t0 = idx[i + 1]
    expiry = t0 + pd.Timedelta(days=days)
    if expiry > idx[-1]:
        return None
    S0 = float(df.open.iloc[i + 1])
    vol0 = float(df.vix.iloc[i]) / 100 * (CALL_SKEW if call else PUT_SKEW)
    T0 = days / 365
    K = strike_for_delta(S0, T0, vol0, call)
    cost = max(bs(S0, K, T0, vol0, call), 0.05) * (1 + SPREAD) + COMMISSION
    hold = take = None
    mx = 0.0
    j = i + 1
    while j < len(df) and idx[j] <= expiry:
        S = float(df.close.iloc[j])
        T = (expiry - idx[j]).days / 365
        last = j + 1 >= len(df) or idx[j + 1] > expiry
        if last:
            val = max(S - K, 0.0) if call else max(K - S, 0.0)
            val = max(val - COMMISSION, 0.0) if val > 0 else 0.0
        else:
            vol = float(df.vix.iloc[j]) / 100 * (CALL_SKEW if call else PUT_SKEW)
            val = max(bs(S, K, T, vol, call) * (1 - SPREAD) - COMMISSION, 0.0)
        m = val / cost
        mx = max(mx, m)
        if take is None and m >= 3 and not last:
            take = m
        if last:
            hold = m
            break
        j += 1
    if hold is None:
        return None
    return hold, (take if take is not None else hold), mx


def summarise(rows):
    if not rows:
        return None
    a = np.array(rows)
    hold, take, mx = a[:, 0], a[:, 1], a[:, 2]
    return {
        "trades": len(a),
        "avg_x_hold": hold.mean(),
        "avg_x_3x_exit": take.mean(),
        "median_x_hold": float(np.median(hold)),
        "pct_worthless": (hold < 0.05).mean() * 100,
        "pct_hit_2x": (mx >= 2).mean() * 100,
        "pct_hit_5x": (mx >= 5).mean() * 100,
        "pct_hit_10x": (mx >= 10).mean() * 100,
    }


def run(data, split="2019-01-01"):
    out = []
    for days in (7, 14):
        per = {}
        for tk, df in data.items():
            for name, (mask, call) in signals(df).items():
                for i in np.flatnonzero(mask.fillna(False).to_numpy()):
                    if i < 252:
                        continue
                    r = simulate(df, i, call, days)
                    if r is None:
                        continue
                    half = "early" if df.index[i] < pd.Timestamp(split) else "late"
                    per.setdefault(name, {"all": [], "early": [], "late": []})
                    per[name]["all"].append(r)
                    per[name][half].append(r)
        for name, d in per.items():
            s = summarise(d["all"])
            e, l = summarise(d["early"]), summarise(d["late"])
            s.update({
                "signal": name, "expiry_days": days,
                "avg_x_hold_early": e["avg_x_hold"] if e else np.nan,
                "avg_x_hold_late": l["avg_x_hold"] if l else np.nan,
                "avg_x_3x_early": e["avg_x_3x_exit"] if e else np.nan,
                "avg_x_3x_late": l["avg_x_3x_exit"] if l else np.nan,
            })
            out.append(s)
    res = pd.DataFrame(out)
    for days in (7, 14):
        m = res.expiry_days == days
        for col in ("avg_x_hold", "avg_x_3x_exit"):
            res.loc[m, "baseline_" + col] = np.where(
                res.loc[m, "signal"].str.contains("_put") | res.loc[m, "signal"].str.contains("down"),
                res.loc[m & (res.signal == "baseline_every_day_put"), col].iloc[0],
                res.loc[m & (res.signal == "baseline_every_day_call"), col].iloc[0])
    best = res[["avg_x_hold", "avg_x_3x_exit"]].max(axis=1)
    early = res[["avg_x_hold_early", "avg_x_3x_early"]].max(axis=1)
    late = res[["avg_x_hold_late", "avg_x_3x_late"]].max(axis=1)
    base = res[["baseline_avg_x_hold", "baseline_avg_x_3x_exit"]].max(axis=1)
    res["edge"] = (res.trades >= 30) & (best > 1.0) & (early > base) & (late > base) \
        & ~res.signal.str.startswith("baseline")
    return res.sort_values(["expiry_days", "avg_x_3x_exit"], ascending=[True, False])


def write(res, data, outdir):
    os.makedirs(outdir, exist_ok=True)
    today = date.today().isoformat()
    res.to_csv(os.path.join(outdir, f"options_signal_study_{today}.csv"), index=False)
    span = ", ".join(f"{k} {v.index[0].date()} to {v.index[-1].date()}" for k, v in data.items())
    lines = [f"# Index options signal study · {today}", "",
             f"Data: {span}. Buy a ~0.20-delta call (bullish) or put (bearish) at the next open after the signal; "
             "model prices from each index's volatility index with skew; 5% spread each way plus commission.",
             "",
             "**Multiple** = what $1 of premium turned into on average (1.00x = break-even, 0.50x = lost half). "
             "**Edge** = beats 1.0x and beats buying every day, in both 2011-2018 and 2019-now, with 30+ trades.",
             "", "Model prices, not real quotes: use this as a ranking of signals, not a promise.", ""]
    for days in (7, 14):
        r = res[res.expiry_days == days]
        lines += [f"## Options expiring {days} days after entry", "",
                  "| Signal | Trades | Avg x (hold) | Avg x (sell at 3x) | Early / late (3x exit) | Worthless % | Hit 2x % | Hit 5x % | Hit 10x % | Edge |",
                  "|---|---|---|---|---|---|---|---|---|---|"]
        for _, x in r.iterrows():
            lines.append(
                f"| {x.signal} | {x.trades} | {x.avg_x_hold:.2f} | {x.avg_x_3x_exit:.2f} | "
                f"{x.avg_x_3x_early:.2f} / {x.avg_x_3x_late:.2f} | {x.pct_worthless:.0f} | {x.pct_hit_2x:.0f} | "
                f"{x.pct_hit_5x:.1f} | {x.pct_hit_10x:.1f} | {'YES' if x.edge else ''} |")
        lines.append("")
    path = os.path.join(outdir, f"options_signal_study_{today}.md")
    with open(path, "w") as f:
        f.write("\n".join(lines))
    print(path)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", default="2010-01-01")
    ap.add_argument("--out", default="research")
    a = ap.parse_args()
    d = load(a.start)
    write(run(d), d, a.out)
