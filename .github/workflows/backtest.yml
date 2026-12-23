#!/usr/bin/env python3
"""
Backtest för Börsagentens regler (Stockholmsbörsen, dagsdata, ca 3 år).

Kör:
    pip install yfinance pandas numpy
    python backtest.py            # riktig data från Yahoo -> backtest_resultat.md + backtest.json
    python backtest.py --demo     # testar koden med påhittad data

Så handlar testet (samma tänk som scannern):
  * Signal på dagens stängning. Köp på NÄSTA dags öppning (inget fusk med kända kurser).
  * Stop = entry - STOP x ATR14. Mål = entry + RR x risken.
  * Om både stop och mål ligger inom samma dag antas stop först (försiktigt).
  * Öppnar kursen under stop (gap) säljs den på öppningskursen, inte på stoppnivån.
  * Tidsstopp: säljs på stängning efter HOLD handelsdagar.
  * Courtage 0,1 % per order (0,2 % tur och retur) dras av.
  * En position per aktie åt gången.
  * Data delas i två: de första 60 % (in-sample) och de sista 40 % (out-of-sample).
    Regler som bara funkar i första delen är troligen anpassade till historiken.

Ett backtest visar vad som hänt, inte vad som kommer hända.
"""
import argparse
import itertools
import json
from datetime import date

import numpy as np
import pandas as pd

TICKERS = {
    "BOL.ST": "Boliden", "HEXA-B.ST": "Hexagon B", "SKF-B.ST": "SKF B",
    "SAAB-B.ST": "Saab B", "SCA-B.ST": "SCA B", "VOLV-B.ST": "Volvo B",
    "ATCO-A.ST": "Atlas Copco A", "INVE-B.ST": "Investor B", "ERIC-B.ST": "Ericsson B",
    "SAND.ST": "Sandvik", "ABB.ST": "ABB", "ALFA.ST": "Alfa Laval",
    "ESSITY-B.ST": "Essity B", "TELIA.ST": "Telia", "SWED-A.ST": "Swedbank A",
    "SEB-A.ST": "SEB A", "SHB-A.ST": "Handelsbanken A", "NDA-SE.ST": "Nordea",
    "ADDT-B.ST": "Addtech B", "HM-B.ST": "H&M B", "EVO.ST": "Evolution",
    "ASSA-B.ST": "Assa Abloy B", "EPI-A.ST": "Epiroc A", "ELUX-B.ST": "Electrolux B",
    "GETI-B.ST": "Getinge B", "KINV-B.ST": "Kinnevik B", "LUMI.ST": "Lundin Mining",
    "SECU-B.ST": "Securitas B", "SKA-B.ST": "Skanska B", "TEL2-B.ST": "Tele2 B",
}

COURTAGE_ROUNDTRIP = 0.002
HOLD = 7
IS_SHARE = 0.6


# ------------------------------------------------------------------ indikatorer
def calc_rsi(close, n=14):
    d = close.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return 100 - 100 / (1 + up / dn.replace(0, np.nan))


def calc_atr(df, n=14):
    prev = df["Close"].shift(1)
    tr = pd.concat([df["High"] - df["Low"], (df["High"] - prev).abs(),
                    (df["Low"] - prev).abs()], axis=1).max(axis=1)
    return tr.rolling(n).mean()


def prepare(df):
    df = df.dropna().copy()
    c = df["Close"]
    df["sma20"] = c.rolling(20).mean()
    df["sma50"] = c.rolling(50).mean()
    df["rsi"] = calc_rsi(c)
    df["atr"] = calc_atr(df)
    df["r5"] = c / c.shift(5) - 1
    df["hi20"] = df["High"].shift(1).rolling(20).max()
    df["volr"] = df["Volume"] / df["Volume"].shift(1).rolling(20).mean()
    df["up"] = (c > df["sma50"]) & (df["sma20"] > df["sma50"])
    return df.dropna()


# ----------------------------------------------------------------- signalregler
def signal_mask(df, setup, rsi_max, prox):
    ok = df["up"] & (df["rsi"] <= 70) & (df["r5"] <= 0.07)
    dip = ok & (df["rsi"] >= 35) & (df["rsi"] <= rsi_max) & (df["Close"] <= df["sma20"] * prox)
    brk = ok & (df["Close"] > df["hi20"]) & (df["volr"] > 1.3)
    if setup == "dip":
        return dip
    if setup == "dip+brk":
        return dip | brk
    if setup == "alla_upptrend":      # jämförelse: ingen finess alls, bara upptrend
        return ok
    raise ValueError(setup)


# ---------------------------------------------------------------------- affärer
def simulate(df, mask, stop_mult, rr, hold=HOLD):
    """Returnerar lista (signaldatum, nettoavkastning, antal dagar, utfall)."""
    trades = []
    o, h, l, c = (df[k].values for k in ("Open", "High", "Low", "Close"))
    atr, m = df["atr"].values, mask.values
    idx = df.index
    n = len(df)
    i = 0
    while i < n - 2:
        if not m[i]:
            i += 1
            continue
        entry = o[i + 1]
        risk = stop_mult * atr[i]
        if risk <= 0 or entry <= 0:
            i += 1
            continue
        stop, target = entry - risk, entry + rr * risk
        exit_px, why, j = None, "tid", i + 1
        last = min(i + hold, n - 1)
        for j in range(i + 1, last + 1):
            if j > i + 1 and o[j] <= stop:
                exit_px, why = o[j], "stop"
                break
            if l[j] <= stop:
                exit_px, why = stop, "stop"
                break
            if j > i + 1 and o[j] >= target:
                exit_px, why = o[j], "mål"
                break
            if h[j] >= target:
                exit_px, why = target, "mål"
                break
        if exit_px is None:
            exit_px = c[last]
            j = last
        ret = exit_px / entry - 1 - COURTAGE_ROUNDTRIP
        trades.append((idx[i], ret, j - i, why, risk / entry))
        i = j + 1
    return trades


def stats(trades):
    if not trades:
        return dict(n=0, win=0, avg=0, pf=0, hold=0, worst=0, stop_pct=0, mal_pct=0)
    r = np.array([t[1] for t in trades])
    gains, losses = r[r > 0].sum(), -r[r <= 0].sum()
    why = [t[3] for t in trades]
    return dict(n=len(r), win=float((r > 0).mean()), avg=float(r.mean()),
                pf=float(gains / losses) if losses > 0 else 99.0,
                hold=float(np.mean([t[2] for t in trades])), worst=float(r.min()),
                stop_pct=why.count("stop") / len(why), mal_pct=why.count("mål") / len(why))


# ------------------------------------------------------------------- datakälla
def load_live():
    import yfinance as yf
    raw = yf.download(list(TICKERS), period="3y", interval="1d", group_by="ticker",
                      auto_adjust=True, progress=False)
    return {t: raw[t] for t in TICKERS if t in raw.columns.get_level_values(0)}


def load_demo():
    rng = np.random.default_rng(3)
    idx = pd.bdate_range(end=pd.Timestamp.today(), periods=750)
    out = {}
    for t in list(TICKERS)[:10]:
        close = 100 * np.exp(np.cumsum(rng.normal(0.0004, 0.016, len(idx))))
        op = close * (1 + rng.normal(0, 0.004, len(idx)))
        hi = np.maximum(close, op) * (1 + rng.uniform(0, 0.01, len(idx)))
        lo = np.minimum(close, op) * (1 - rng.uniform(0, 0.01, len(idx)))
        out[t] = pd.DataFrame({"Open": op, "High": hi, "Low": lo, "Close": close,
                               "Volume": rng.integers(8e5, 2e6, len(idx)).astype(float)}, index=idx)
    return out


# ------------------------------------------------------------------------ körning
def pct(x):
    return f"{x * 100:+.2f} %"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--demo", action="store_true")
    a = ap.parse_args()
    raw = load_demo() if a.demo else load_live()
    data = {t: prepare(df) for t, df in raw.items()}
    data = {t: d for t, d in data.items() if len(d) > 200}
    if len(data) < 5:
        raise SystemExit("För få aktier laddades – avbryter.")

    all_dates = sorted(set().union(*[set(d.index) for d in data.values()]))
    split = all_dates[int(len(all_dates) * IS_SHARE)]
    first, last = all_dates[0].date(), all_dates[-1].date()

    # buy & hold-jämförelse (lika vikt) över samma tid
    bh = np.mean([d["Close"].iloc[-1] / d["Close"].iloc[0] - 1 for d in data.values()])

    grid = []
    for setup in ("dip", "dip+brk"):
        for rsi_max, prox in itertools.product((52, 58, 65), (1.01, 1.02)):
            for stop_mult, rr in itertools.product((1.5, 2.0), (1.5, 2.0)):
                grid.append((setup, rsi_max, prox, stop_mult, rr))
    grid.append(("alla_upptrend", 70, 9.9, 1.5, 2.0))   # baslinje

    rows = []
    for setup, rsi_max, prox, sm, rr in grid:
        tr_is, tr_oos = [], []
        for t, d in data.items():
            for tr in simulate(d, signal_mask(d, setup, rsi_max, prox), sm, rr):
                (tr_is if tr[0] < split else tr_oos).append(tr)
        rows.append(dict(setup=setup, rsi_max=rsi_max, prox=prox, stop=sm, rr=rr,
                         is_=stats(tr_is), oos=stats(tr_oos), alla=stats(tr_is + tr_oos)))

    cur = next(r for r in rows if r["setup"] == "dip" and r["rsi_max"] == 52
               and r["prox"] == 1.01 and r["stop"] == 1.5 and r["rr"] == 2.0)
    base = rows[-1]

    L = [f"# Backtest Börsagent – {date.today().isoformat()}" + (" (DEMO-DATA)" if a.demo else ""), "",
         f"Period {first} till {last}, {len(data)} aktier. In-sample till {split.date()}, out-of-sample därefter.",
         f"Köp nästa dags öppning, courtage {COURTAGE_ROUNDTRIP:.1%} tur och retur, tidsstopp {HOLD} handelsdagar.",
         f"Köp-och-håll lika vikt över hela perioden: {pct(bh)}.", "",
         "## Dagens regler (dipp, RSI max 52, nära SMA20 +1 %, stop 1,5xATR, mål 2R)", "",
         "| Del | Affärer | Vinstandel | Snitt per affär | Profit factor | Snitt dagar | Träffade stop | Träffade mål |",
         "|---|---|---|---|---|---|---|---|"]
    for k, nm in (("is_", "In-sample"), ("oos", "Out-of-sample"), ("alla", "Alla")):
        s = cur[k]
        L.append(f"| {nm} | {s['n']} | {s['win']:.0%} | {pct(s['avg'])} | {s['pf']:.2f} | {s['hold']:.1f} | {s['stop_pct']:.0%} | {s['mal_pct']:.0%} |")
    s = base["alla"]
    L += ["", f"Baslinje (köp varje upptrendsdag utan finess, samma stop/mål): {s['n']} affärer, "
              f"vinstandel {s['win']:.0%}, snitt {pct(s['avg'])}, profit factor {s['pf']:.2f}.", "",
          "## Alla varianter, sorterade efter out-of-sample-snitt (minst 30 affärer)", "",
          "| Setup | RSI max | Nära SMA20 | Stop xATR | Mål R | Affärer IS/OOS | Snitt IS | Snitt OOS | Vinstandel OOS | PF OOS |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    ranked = sorted([r for r in rows[:-1] if r["oos"]["n"] >= 30], key=lambda r: -r["oos"]["avg"])
    for r in ranked:
        L.append(f"| {r['setup']} | {r['rsi_max']} | +{(r['prox'] - 1):.0%} | {r['stop']} | {r['rr']} | "
                 f"{r['is_']['n']}/{r['oos']['n']} | {pct(r['is_']['avg'])} | {pct(r['oos']['avg'])} | "
                 f"{r['oos']['win']:.0%} | {r['oos']['pf']:.2f} |")
    L += ["", "Läsning: en regel är intressant först när snittet är positivt i BÅDA delarna och antalet affärer är stort nog.",
          "Skillnader på några tiondels procent mellan varianter är brus. Underlag, inte personlig rådgivning."]
    open("backtest_resultat.md", "w", encoding="utf-8").write("\n".join(L))
    json.dump(dict(period=[str(first), str(last)], split=str(split.date()), buyhold=bh, rows=rows),
              open("backtest.json", "w"), ensure_ascii=False, indent=1, default=float)
    print("\n".join(L))


if __name__ == "__main__":
    main()
