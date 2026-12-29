# Börsagent v3 – USA tillagt

Filer att lägga i förrådet marhut80/borsagent (ersätter/lägger till):
- borsagent.py (ny: --marknad us)
- backtest.py (ny: --marknad us)
- .github/workflows/scan-us.yml (ny: körs 21:30 UTC vardagar, efter USA-stängning)
- .github/workflows/scan.yml och backtest.yml (små ändringar: git pull --rebase, USA-backtest)

Första steg efter uppladdning: Actions > "Borsagent backtest" > Run workflow. Den kör nu både Stockholm och USA.
Därefter: Actions > "Borsagent scan USA" > Run workflow för första USA-skanningen.

Att kontrollera själv:
- ETF-tickers (SXR8.DE m.fl.) finns på Avanza. Saknas de på Yahoo hoppas de över och skrivs i loggen.
- Courtage/valutaväxling för USA är antaget till 0,5 % per order (COURTAGE_PCT_US). Justera efter din Avanza-klass.
- CAPITAL = 2000 kr: de flesta amerikanska aktier kostar mer än 1 aktie rymmer inom 30 % av kapitalet. Höj CAPITAL eller räkna med att bara ETF:er blir köpbara.
