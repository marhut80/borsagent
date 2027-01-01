"""Hämtar nästa rapportdatum, utdelningsdag, börsvärde och direktavkastning från Yahoo Finance
för alla aktier som finns i data.json. Körs en gång i veckan. Skriver bolagsinfo.json.
Saknas ett värde hos Yahoo lämnas det tomt (null), skriptet kraschar inte."""
import json, sys, time, datetime as dt
import yfinance as yf

def to_date(v):
    """Gör om Yahoos olika datumformat till 'ÅÅÅÅ-MM-DD', annars None."""
    if v is None: return None
    if isinstance(v, (list, tuple)):
        v = [x for x in v if x is not None]
        v = min(v) if v else None
        if v is None: return None
    if isinstance(v, (int, float)):
        try: return dt.datetime.utcfromtimestamp(v).strftime("%Y-%m-%d")
        except Exception: return None
    if hasattr(v, "strftime"): return v.strftime("%Y-%m-%d")
    s = str(v)[:10]
    return s if len(s) == 10 and s[4] == "-" else None

def framtida(d):
    return d if d and d >= dt.date.today().isoformat() else None

def hamta(ticker):
    out = {"rapport": None, "exdag": None, "borsvarde_mdkr": None, "utdelning_pct": None}
    tk = yf.Ticker(ticker)
    try:
        cal = tk.calendar or {}
        out["rapport"] = framtida(to_date(cal.get("Earnings Date")))
        out["exdag"] = framtida(to_date(cal.get("Ex-Dividend Date")))
    except Exception as e:
        print(f"  kalender saknas: {e}")
    try:
        info = tk.info or {}
        mc = info.get("marketCap")
        if mc: out["borsvarde_mdkr"] = round(mc / 1e9, 1)   # i miljarder i aktiens egen valuta
        dy = info.get("dividendYield")
        if dy is not None: out["utdelning_pct"] = round(dy if dy > 0.5 else dy * 100, 2)
    except Exception as e:
        print(f"  info saknas: {e}")
    return out

def main():
    tickers = [r["ticker"] for r in json.load(open("data.json", encoding="utf-8"))]
    res, miss = {}, 0
    for i, t in enumerate(tickers, 1):
        try:
            res[t] = hamta(t)
        except Exception as e:
            print(f"{t}: fel {e}"); res[t] = {}; miss += 1
        print(f"{i}/{len(tickers)} {t} {res[t].get('rapport')}")
        time.sleep(1.5)   # lugnt tempo så Yahoo inte stänger av oss
    if miss > len(tickers) // 2:
        print("För många misslyckade. Skriver inte över gamla filen."); sys.exit(1)
    json.dump({"uppdaterad": dt.datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"), "bolag": res},
              open("bolagsinfo.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("Klart.")

if __name__ == "__main__":
    main()
