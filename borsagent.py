#!/usr/bin/env python3
"""
Börsagent v2 – daglig scanner för Stockholmsbörsen.

Kör:
    pip install yfinance pandas numpy requests
    python borsagent.py            # live-data, skriver rapport_YYYY-MM-DD.md
    python borsagent.py --demo     # testar logiken med påhittad data (ingen internet)

Valfritt: skicka rapporten till Telegram genom att sätta miljövariablerna
TELEGRAM_TOKEN och TELEGRAM_CHAT_ID.

OBS: Scannern hittar KANDIDATER utifrån regler. Den förutser inte kursen och är
ingen personlig rådgivning. Kontrollera alltid aktuell kurs innan du lägger order.
"""
import argparse
import math
import os
from datetime import date

import numpy as np
import pandas as pd

# ---------------------------------------------------------------- inställningar
CAPITAL = 2_000         # kapital du handlar med (kr) – ÄNDRA när du ändrar testsumman
RISK_PCT = 0.01         # max risk per affär (1 % av kapitalet)
MAX_POS_PCT = 0.30      # max andel av kapitalet i en enskild aktie
ATR_STOP = 2.0          # stop loss = entry - 2 x ATR   (v2: backtest visade bäst resultat med 2 x)
RR = 3.0                # mål = 3 x risken               (v2)
HOLD_DAYS = 20          # tidsstopp: sälj senast efter 20 handelsdagar (v2, var 7)
MOM_DAYS = 63           # momentum = avkastning senaste 63 handelsdagar, rankas mellan aktierna
MOM_TOP = 0.80          # topp 20 % = momentum-rank >= 0,80
COURTAGE_PCT = 0.001    # ANTAGANDE: 0,1 % per order. Ändra till din courtageklass!
WEEKLY_FIT = (0.012, 0.035)  # önskad daglig rörlighet (ATR i % av kursen)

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


# ------------------------------------------------------------------ indikatorer
def calc_rsi(close, n=14):
    delta = close.diff()
    up = delta.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    down = (-delta.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    rs = up / down.replace(0, np.nan)
    return 100 - 100 / (1 + rs)


def calc_atr(df, n=14):
    prev = df["Close"].shift(1)
    tr = pd.concat([df["High"] - df["Low"],
                    (df["High"] - prev).abs(),
                    (df["Low"] - prev).abs()], axis=1).max(axis=1)
    return tr.rolling(n).mean()


# --------------------------------------------------------------------- analys
def analyze(ticker, df):
    df = df.dropna()
    if len(df) < 60:
        return None
    c, h, v = df["Close"], df["High"], df["Volume"]
    sma20, sma50 = c.rolling(20).mean().iloc[-1], c.rolling(50).mean().iloc[-1]
    rsi, atr = calc_rsi(c).iloc[-1], calc_atr(df).iloc[-1]
    last = float(c.iloc[-1])
    r5 = last / float(c.iloc[-6]) - 1
    mom = last / float(c.iloc[-MOM_DAYS - 1]) - 1 if len(c) > MOM_DAYS else None
    hi20 = float(h.iloc[-21:-1].max())
    volr = float(v.iloc[-1] / v.iloc[-21:-1].mean()) if v.iloc[-21:-1].mean() > 0 else 1.0
    atrp = float(atr) / last
    uptrend = last > sma50 and sma20 > sma50
    downtrend = last < sma50 and sma20 < sma50

    verdict, reason, entry = "BEVAKA", "Ingen tydlig setup just nu", None
    score = 0
    if rsi > 70 or r5 > 0.07:
        verdict, reason = "UNDVIK", f"Överköpt eller upprusad (RSI {rsi:.0f}, 5 d {r5:+.1%}) – jaga inte"
    elif downtrend:
        verdict, reason = "UNDVIK", "Nedtrend (under SMA50, SMA20 under SMA50)"
    elif uptrend and last > hi20 and volr > 1.3:
        verdict, reason, entry, score = "BREAKOUT", f"Över 20-dagars topp {hi20:.2f} på volym x{volr:.1f}", last, 3
    elif uptrend and 35 <= rsi <= 52 and last <= sma20 * 1.01:
        verdict, reason, entry, score = "DIPP I UPPTREND", f"Tillbaka mot SMA20 ({sma20:.2f}) i upptrend, RSI {rsi:.0f}", last, 3
    elif uptrend:
        entry = float(sma20)
        reason = f"Upptrend, men för högt just nu. Bevaka dipp mot {sma20:.2f}"

    out = dict(ticker=ticker, name=TICKERS.get(ticker, ticker), last=last, rsi=float(rsi),
               atrp=atrp, r5=r5, mom=mom, mom_rank=None, verdict=verdict, reason=reason, score=score, notes=[])
    if entry is None:
        return out

    risk = ATR_STOP * float(atr)
    stop, target = entry - risk, entry + RR * risk
    if verdict == "DIPP I UPPTREND" and hi20 < entry + 1.5 * risk:
        out["notes"].append("20-dagarstoppen ligger nära – mindre luft upp (ej testat i backtesten, bara en varning)")
    qty = math.floor(min(CAPITAL * RISK_PCT / risk, CAPITAL * MAX_POS_PCT / entry))
    gain = (target - entry) / entry
    if WEEKLY_FIT[0] <= atrp <= WEEKLY_FIT[1]:
        out["score"] += 1
    else:
        out["notes"].append(f"Rörlighet (ATR {atrp:.1%}) ligger utanför ditt intervall")
    if volr > 1.3:
        out["score"] += 1
    if gain > 0.04:
        out["notes"].append(f"Målet ({gain:+.1%}) tar tid: räkna med upp till {HOLD_DAYS} handelsdagar (ca 4 veckor), inte en vecka")
    if verdict == "BREAKOUT":
        out["notes"].append("Breakout är inte validerat i backtesten – dippar i upptrend har bättre stöd")
    if qty < 1:
        out["notes"].append("Kapitalet räcker inte för 1 aktie med 1 % risk")
    if 2 * COURTAGE_PCT / gain > 0.25:
        out["notes"].append("Courtaget äter över 25 % av målvinsten")
    out.update(entry=entry, stop=stop, target=target, qty=qty, gain=gain,
               stop_pct=(stop - entry) / entry, risk_kr=qty * risk, pos_kr=qty * entry)
    return out


def add_momentum_rank(results):
    """Rankar aktierna mot varandra på 63 dagars avkastning (1,0 = starkast) och justerar poäng/noteringar."""
    vals = sorted(r["mom"] for r in results if r.get("mom") is not None)
    for r in results:
        if r.get("mom") is None or len(vals) < 5:
            continue
        below = sum(v < r["mom"] for v in vals)
        r["mom_rank"] = below / (len(vals) - 1)
        if r["verdict"] in ("BREAKOUT", "DIPP I UPPTREND"):
            if r["mom_rank"] >= MOM_TOP:
                r["score"] += 2
                r["notes"].append(f"Momentum: topp {round((1 - MOM_TOP) * 100)} % av dina 30 aktier ({r['mom']:+.0%} på {MOM_DAYS} dagar) – starkaste setupen i backtesten")
            elif r["mom_rank"] < 0.5:
                r["notes"].append(f"Svagt momentum (rank {r['mom_rank']:.0%}) – backtesten var starkast för topp {round((1 - MOM_TOP) * 100)} %")


def earnings_soon(ticker, days=7):
    """Returnerar rapportdatum om det ligger inom `days` dagar, annars None."""
    try:
        import yfinance as yf
        cal = yf.Ticker(ticker).calendar
        dates = cal.get("Earnings Date") if isinstance(cal, dict) else None
        for d in dates or []:
            if 0 <= (d - date.today()).days <= days:
                return d
    except Exception:
        pass
    return None


# ------------------------------------------------------------------- datakälla
def load_live():
    import yfinance as yf
    raw = yf.download(list(TICKERS), period="6mo", interval="1d",
                      group_by="ticker", auto_adjust=True, progress=False)
    return {t: raw[t] for t in TICKERS if t in raw.columns.get_level_values(0)}


def load_demo():
    rng = np.random.default_rng(7)
    idx = pd.bdate_range(end=pd.Timestamp.today(), periods=130)
    data = {}
    for i, t in enumerate(list(TICKERS)[:12]):
        drift = rng.choice([-0.0015, 0.0, 0.0012, 0.002])
        close = 100 * np.exp(np.cumsum(rng.normal(drift, 0.017, len(idx))))
        high = close * (1 + rng.uniform(0.002, 0.015, len(idx)))
        low = close * (1 - rng.uniform(0.002, 0.015, len(idx)))
        vol = rng.integers(8e5, 2e6, len(idx)).astype(float)
        data[t] = pd.DataFrame({"Open": close, "High": high, "Low": low,
                                "Close": close, "Volume": vol}, index=idx)
    return data


# ---------------------------------------------------------------------- rapport
def build_report(results, demo):
    today = date.today().isoformat()
    lines = [f"# Börsagent – {today}" + (" (DEMO-DATA)" if demo else ""), "",
             f"Kapital {CAPITAL:,} kr | risk/affär {RISK_PCT:.0%} | stop {ATR_STOP}×ATR | mål {RR}:1 | tidsstopp {HOLD_DAYS} handelsdagar".replace(",", " "),
             ""]
    cands = sorted([r for r in results if r["verdict"] in ("BREAKOUT", "DIPP I UPPTREND")],
                   key=lambda r: -r["score"])
    lines.append("## Kandidater")
    if not cands:
        lines.append("Inga tydliga setups idag. Att inte handla är också en position.")
    for r in cands:
        lines += [f"### {r['name']} ({r['ticker']}) – {r['verdict']}",
                  f"Kurs {r['last']:.2f} | RSI {r['rsi']:.0f} | ATR {r['atrp']:.1%} | poäng {r['score']}" + (f" | momentum-rank {r['mom_rank']:.0%}" if r.get("mom_rank") is not None else ""),
                  f"Entry ≈ {r['entry']:.2f} | Stop {r['stop']:.2f} ({r['stop_pct']:.1%}) | Mål {r['target']:.2f} ({r['gain']:+.1%})",
                  f"Antal: {r['qty']} st (≈ {r['pos_kr']:.0f} kr), risk ≈ {r['risk_kr']:.0f} kr",
                  f"Varför: {r['reason']}"]
        eds = earnings_soon(r["ticker"]) if not demo else None
        if eds:
            r["notes"].append(f"RAPPORT {eds} – undvik att hålla över rapporten")
        lines += [f"Obs: {n}" for n in r["notes"]] + [""]
    watch = [r for r in results if r["verdict"] == "BEVAKA" and r.get("entry")]
    if watch:
        lines.append("## Bevaka (limit-nivåer)")
        lines += [f"- {r['name']}: {r['reason']}" for r in watch]
        lines.append("")
    avoid = [r for r in results if r["verdict"] == "UNDVIK"]
    if avoid:
        lines.append("## Undvik")
        lines += [f"- {r['name']}: {r['reason']}" for r in avoid]
        lines.append("")
    lines.append("_Underlag, inte personlig rådgivning. Kontrollera kurs och rapportdatum innan du handlar._")
    return "\n".join(lines)


def send_telegram(text):
    token, chat = os.getenv("TELEGRAM_TOKEN"), os.getenv("TELEGRAM_CHAT_ID")
    if not (token and chat):
        return
    import requests
    requests.post(f"https://api.telegram.org/bot{token}/sendMessage",
                  data={"chat_id": chat, "text": text[:4000]}, timeout=15)


def write_dashboard(results, demo, folder):
    """Skriver dashboard.html (öppnas dubbelklickande i webbläsaren)."""
    import json
    from datetime import datetime
    tpl_path = os.path.join(folder, "dashboard_mall.html")
    if not os.path.exists(tpl_path):
        print("OBS: dashboard_mall.html saknas i mappen – dashboard hoppas över.")
        return
    payload = {"results": results,
               "meta": {"updated": datetime.now().strftime("%Y-%m-%d %H:%M"), "capital": CAPITAL,
                        "risk_pct": RISK_PCT, "demo": bool(demo)}}
    blob = json.dumps(payload, ensure_ascii=False, default=float).replace("</", "<\\/")
    with open(tpl_path, encoding="utf-8") as f:
        html = f.read().replace("__DATA__", blob, 1)
    with open(os.path.join(folder, "dashboard.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("Dashboard uppdaterad: dashboard.html")


def write_data_json(results, demo, folder):
    """Skriver data.json (platt tabell) som Claude läser in i dashboarden."""
    import json
    from datetime import datetime
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    rows = []
    for r in results:
        rows.append({
            "ticker": r["ticker"], "namn": r["name"], "kurs": round(r["last"], 2),
            "rsi": round(r["rsi"], 1), "atr_pct": round(r["atrp"], 4),
            "forandring_5d": round(r["r5"], 4), "beslut": r["verdict"], "skal": r["reason"],
            "poang": r["score"],
            "mom_rank": round(r["mom_rank"], 3) if r.get("mom_rank") is not None else None,
            "mom_pct": round(r["mom"], 4) if r.get("mom") is not None else None,
            "innehav_dagar": HOLD_DAYS,
            "entry": round(r["entry"], 2) if r.get("entry") is not None else None,
            "stop": round(r["stop"], 2) if r.get("stop") is not None else None,
            "mal": round(r["target"], 2) if r.get("target") is not None else None,
            "antal": r.get("qty"),
            "vinst_pct": round(r["gain"], 4) if r.get("gain") is not None else None,
            "stop_pct": round(r["stop_pct"], 4) if r.get("stop_pct") is not None else None,
            "risk_kr": round(r["risk_kr"]) if r.get("risk_kr") is not None else None,
            "position_kr": round(r["pos_kr"]) if r.get("pos_kr") is not None else None,
            "anm": " | ".join(r.get("notes", [])), "uppdaterad": stamp, "demo": bool(demo),
        })
    with open(os.path.join(folder, "data.json"), "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False)
    print("Data för dashboarden sparad: data.json")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--demo", action="store_true", help="använd påhittad data")
    args = ap.parse_args()
    data = load_demo() if args.demo else load_live()
    results = [r for t, df in data.items() if (r := analyze(t, df))]
    if len(results) < 5:
        print(f"\nFEL: bara {len(results)} av {len(TICKERS)} aktier gick att hämta. "
              "Ingen rapport eller dashboard skrevs, så du slipper missvisande tomma resultat.\n"
              "Kontrollera internet, eller kör igen om en stund. Om det upprepas: skicka felmeddelandena ovan till Claude.")
        raise SystemExit(1)
    add_momentum_rank(results)
    report = build_report(results, args.demo)
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, f"rapport_{date.today().isoformat()}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(report)
    print(report)
    write_dashboard(results, args.demo, here)
    write_data_json(results, args.demo, here)
    send_telegram(report)


if __name__ == "__main__":
    main()
