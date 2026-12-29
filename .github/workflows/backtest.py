#!/usr/bin/env python3
"""
Backtest 2 för Börsagenten: längre innehav, momentum och marknadsfilter.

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

US_TICKERS = {
    "AAPL": "Apple", "MSFT": "Microsoft", "NVDA": "Nvidia", "GOOGL": "Alphabet A",
    "AMZN": "Amazon", "META": "Meta", "AVGO": "Broadcom", "TSLA": "Tesla",
    "LLY": "Eli Lilly", "JPM": "JPMorgan", "V": "Visa", "UNH": "UnitedHealth",
    "XOM": "Exxon Mobil", "COST": "Costco", "HD": "Home Depot", "PG": "Procter & Gamble",
    "NFLX": "Netflix", "CAT": "Caterpillar", "GE": "GE Aerospace", "ORCL": "Oracle",
    "AMD": "AMD", "CRM": "Salesforce", "ABBV": "AbbVie", "WMT": "Walmart", "KO": "Coca-Cola",
    "SXR8.DE": "iShares Core S&P 500 (UCITS)", "SXRV.DE": "iShares Nasdaq 100 (UCITS)",
    "QDVE.DE": "iShares S&P 500 IT (UCITS)", "EUNL.DE": "iShares MSCI World (UCITS)",
    "XDWD.DE": "Xtrackers MSCI World (UCITS)",
}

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
    "ALIV-SDB.ST": "Autoliv SDB", "AZN.ST": "AstraZeneca", "NIBE-B.ST": "NIBE B",
    "LIFCO-B.ST": "Lifco B", "INDT.ST": "Indutrade", "LATO-B.ST": "Latour B",
    "INDU-C.ST": "Industrivärden C", "LUND-B.ST": "Lundbergs B", "BURE.ST": "Bure Equity",
    "EQT.ST": "EQT", "AXFO.ST": "Axfood", "HOLM-B.ST": "Holmen B", "SSAB-B.ST": "SSAB B",
    "TREL-B.ST": "Trelleborg B", "BEIJ-B.ST": "Beijer Ref B", "AAK.ST": "AAK",
    "SOBI.ST": "Sobi", "HUSQ-B.ST": "Husqvarna B", "THULE.ST": "Thule", "MTRS.ST": "Munters",
    "DOM.ST": "Dometic", "LOOMIS.ST": "Loomis", "SAVE.ST": "Nordnet", "WALL-B.ST": "Wallenstam B",
    "BALD-B.ST": "Balder B", "CAST.ST": "Castellum", "PEAB-B.ST": "Peab B", "AFRY.ST": "AFRY",
    "NOLA-B.ST": "Nolato B", "HMS.ST": "HMS Networks",
}

COURTAGE_ROUNDTRIP = 0.002   # USA (--marknad us): 0,010 = 0,5 % per order inkl. valutaväxling (ANTAGANDE). Valutarörelse ingår inte.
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
def load_live(tickers=None):
    import yfinance as yf
    tickers = tickers or TICKERS
    raw = yf.download(list(tickers), period="3y", interval="1d", group_by="ticker",
                      auto_adjust=True, progress=False)
    have = set(raw.columns.get_level_values(0))
    missing = [t for t in tickers if t not in have or raw[t]["Close"].dropna().empty]
    if missing:
        print("OBS: ingen data från Yahoo för: " + ", ".join(missing))
    return {t: raw[t] for t in tickers if t in have and t not in missing}


def load_demo(tickers=None):
    rng = np.random.default_rng(3)
    idx = pd.bdate_range(end=pd.Timestamp.today(), periods=750)
    out = {}
    for t in list(tickers or TICKERS)[:10]:
        close = 100 * np.exp(np.cumsum(rng.normal(0.0004, 0.016, len(idx))))
        op = close * (1 + rng.normal(0, 0.004, len(idx)))
        hi = np.maximum(close, op) * (1 + rng.uniform(0, 0.01, len(idx)))
        lo = np.minimum(close, op) * (1 - rng.uniform(0, 0.01, len(idx)))
        out[t] = pd.DataFrame({"Open": op, "High": hi, "Low": lo, "Close": close,
                               "Volume": rng.integers(8e5, 2e6, len(idx)).astype(float)}, index=idx)
    return out


def pct(x):
    return f"{x * 100:+.2f} %"


# ------------------------------------------------------------------------ test 2
def add_cross_section(data):
    """Lägger till momentum-rank (0-1, 1 = starkast) och marknadsfilter på varje aktie."""
    closes = pd.DataFrame({t: d["Close"] for t, d in data.items()}).sort_index().ffill()
    ranks = {n: closes.pct_change(n).rank(axis=1, pct=True) for n in (63, 126)}
    proxy = (closes / closes.bfill().iloc[0]).mean(axis=1)           # lika vikt-index av de 30
    mkt_up = (proxy > proxy.rolling(50).mean()) & (proxy.rolling(50).mean() > proxy.rolling(150).mean())
    for t, d in data.items():
        d["mom63"] = ranks[63][t].reindex(d.index)
        d["mom126"] = ranks[126][t].reindex(d.index)
        d["mkt_up"] = mkt_up.reindex(d.index).fillna(False).astype(bool)


def tstat(trades):
    r = np.array([t[1] for t in trades])
    return float(r.mean() / (r.std(ddof=1) / np.sqrt(len(r)))) if len(r) > 5 and r.std() > 0 else 0.0


def evaluate(data, split, maskfn, sm, rr, hold):
    a, b = [], []
    for d in data.values():
        for tr in simulate(d, maskfn(d), sm, rr, hold):
            (a if tr[0] < split else b).append(tr)
    return stats(a), stats(b), tstat(a + b)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--marknad", choices=("se", "us"), default="se", help="se (Stockholm, standard) eller us (USA)")
    a = ap.parse_args()
    global COURTAGE_ROUNDTRIP
    tickers = US_TICKERS if a.marknad == "us" else TICKERS
    if a.marknad == "us":
        COURTAGE_ROUNDTRIP = 0.010   # ANTAGANDE: 0,5 % per order inkl. valutaväxling. Själva valutarörelsen ingår inte.
    suffix = "_us" if a.marknad == "us" else ""
    raw = load_demo(tickers) if a.demo else load_live(tickers)
    data = {t: prepare(df) for t, df in raw.items()}
    data = {t: d for t, d in data.items() if len(d) > 200}
    if len(data) < 5:
        raise SystemExit("För få aktier laddades – avbryter.")
    add_cross_section(data)
    all_dates = sorted(set().union(*[set(d.index) for d in data.values()]))
    split = all_dates[int(len(all_dates) * IS_SHARE)]
    first, last = all_dates[0].date(), all_dates[-1].date()

    base_cache = {}

    def baseline(sm, rr, hold):
        k = (sm, rr, hold)
        if k not in base_cache:
            base_cache[k] = evaluate(data, split, lambda d: signal_mask(d, "alla_upptrend", 70, 9.9), sm, rr, hold)
        return base_cache[k]

    dip = lambda d: signal_mask(d, "dip", 52, 1.01)
    allup = lambda d: signal_mask(d, "alla_upptrend", 70, 9.9)
    tests = {}

    # 1. Längre innehav
    v = []
    for hold, sm, rr in itertools.product((7, 15, 20), (1.5, 2.0, 3.0), (2.0, 3.0)):
        v.append((f"dipp, innehav {hold} d, stop {sm}x, mål {rr}R", dip, sm, rr, hold))
    tests["1. Längre innehav (dippregeln som den är idag)"] = v

    # 2. Momentum
    v = []
    for lb, thr, base_name, fn in itertools.product((63, 126), (0.67, 0.8), ("dipp", "alla upptrend"), (dip, allup)):
        if (base_name == "dipp") != (fn is dip):
            continue
        for hold, (sm, rr) in itertools.product((7, 20), ((1.5, 2.0), (2.0, 3.0))):
            def mf(d, fn=fn, lb=lb, thr=thr):
                return fn(d) & (d[f"mom{lb}"] >= thr)
            v.append((f"{base_name} + topp {int(round((1 - thr) * 100))} % momentum ({lb} d), innehav {hold} d, stop {sm}x, mål {rr}R", mf, sm, rr, hold))
    tests["2. Momentum (bara de som stigit mest)"] = v

    # 3. Marknadsfilter
    v = []
    for fn, nm in ((dip, "dipp"), (allup, "alla upptrend")):
        for hold, (sm, rr) in itertools.product((7, 20), ((1.5, 2.0), (2.0, 3.0))):
            v.append((f"{nm} + marknaden i upptrend, innehav {hold} d, stop {sm}x, mål {rr}R",
                      lambda d, fn=fn: fn(d) & d["mkt_up"], sm, rr, hold))
            v.append((f"{nm} + marknaden NEDåt (kontroll), innehav {hold} d, stop {sm}x, mål {rr}R",
                      lambda d, fn=fn: fn(d) & ~d["mkt_up"], sm, rr, hold))
    tests["3. Marknadsfilter (index i upptrend)"] = v

    L = [f"# Backtest 2 Börsagent{' USA' if a.marknad == 'us' else ''} – {date.today().isoformat()}" + (" (DEMO-DATA)" if a.demo else ""), "",
         f"Period {first} till {last}, {len(data)} aktier. In-sample till {split.date()}, out-of-sample därefter.",
         f"Köp nästa dags öppning, courtage {COURTAGE_ROUNDTRIP:.1%} tur och retur.",
         "Kolumnen 'Över baslinje' = snitt per affär minus snittet för att köpa vilken upptrendsdag som helst med samma stop/mål/innehav.",
         "OK = över baslinjen i BÅDA delarna och minst 50 affärer i senare delen. t = t-värde över hela perioden (över ca 2 är bra, men affärerna överlappar så det är optimistiskt).", ""]
    summary, out_json = [], {}
    for name, variants in tests.items():
        rows = []
        for label, fn, sm, rr, hold in variants:
            s_is, s_oos, t = evaluate(data, split, fn, sm, rr, hold)
            b_is, b_oos, _ = baseline(sm, rr, hold)
            ok = (s_is["avg"] > b_is["avg"] and s_oos["avg"] > b_oos["avg"] and s_oos["n"] >= 50
                  and s_is["avg"] > 0 and s_oos["avg"] > 0)
            rows.append(dict(label=label, is_=s_is, oos=s_oos, t=t, edge_is=s_is["avg"] - b_is["avg"],
                             edge_oos=s_oos["avg"] - b_oos["avg"], base_is=b_is["avg"], base_oos=b_oos["avg"], ok=ok))
        rows = [r for r in rows if r["oos"]["n"] >= 20]
        rows.sort(key=lambda r: -(r["edge_is"] + r["edge_oos"]))
        out_json[name] = rows
        L += [f"## {name}", "",
              "| Variant | Affärer IS/OOS | Snitt IS | Snitt OOS | Över baslinje IS/OOS | Vinstandel OOS | PF OOS | t | OK |",
              "|---|---|---|---|---|---|---|---|---|"]
        for r in rows[:14]:
            L.append(f"| {r['label']} | {r['is_']['n']}/{r['oos']['n']} | {pct(r['is_']['avg'])} | {pct(r['oos']['avg'])} | "
                     f"{pct(r['edge_is'])} / {pct(r['edge_oos'])} | {r['oos']['win']:.0%} | {r['oos']['pf']:.2f} | {r['t']:.1f} | {'OK' if r['ok'] else ''} |")
        L.append("")
        summary.append(f"- {name}: {sum(r['ok'] for r in rows)} av {len(rows)} varianter klarar OK-kravet.")
    L += ["## Sammanfattning", ""] + summary + ["",
          "Många varianter testas, så några klarar kravet av ren slump. Kräv därför att samma idé funkar i flera närliggande varianter.",
          "Underlag, inte personlig rådgivning."]
    open(f"backtest_resultat{suffix}.md", "w", encoding="utf-8").write("\n".join(L))
    json.dump(out_json, open(f"backtest{suffix}.json", "w"), ensure_ascii=False, indent=1, default=float)
    print("\n".join(L))


if __name__ == "__main__":
    main()
