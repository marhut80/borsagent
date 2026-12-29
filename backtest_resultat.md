# Backtest 2 Börsagent – 2026-12-29

Period 2024-03-08 till 2026-12-29, 60 aktier. In-sample till 2025-11-13, out-of-sample därefter.
Köp nästa dags öppning, courtage 0.2% tur och retur.
Kolumnen 'Över baslinje' = snitt per affär minus snittet för att köpa vilken upptrendsdag som helst med samma stop/mål/innehav.
OK = över baslinjen i BÅDA delarna och minst 50 affärer i senare delen. t = t-värde över hela perioden (över ca 2 är bra, men affärerna överlappar så det är optimistiskt).

## 1. Längre innehav (dippregeln som den är idag)

| Variant | Affärer IS/OOS | Snitt IS | Snitt OOS | Över baslinje IS/OOS | Vinstandel OOS | PF OOS | t | OK |
|---|---|---|---|---|---|---|---|---|
| dipp, innehav 15 d, stop 2.0x, mål 3.0R | 612/403 | +0.16 % | +0.71 % | +0.38 % / +0.46 % | 51% | 1.32 | 2.0 | OK |
| dipp, innehav 20 d, stop 2.0x, mål 3.0R | 551/360 | -0.07 % | +0.90 % | +0.27 % / +0.56 % | 52% | 1.39 | 1.4 |  |
| dipp, innehav 15 d, stop 3.0x, mål 2.0R | 566/382 | +0.26 % | +0.82 % | +0.48 % / +0.34 % | 56% | 1.36 | 2.3 | OK |
| dipp, innehav 20 d, stop 2.0x, mål 2.0R | 559/365 | -0.07 % | +0.79 % | +0.26 % / +0.54 % | 52% | 1.33 | 1.3 |  |
| dipp, innehav 15 d, stop 3.0x, mål 3.0R | 566/382 | +0.23 % | +0.86 % | +0.44 % / +0.31 % | 56% | 1.38 | 2.2 | OK |
| dipp, innehav 20 d, stop 1.5x, mål 3.0R | 619/397 | -0.16 % | +0.93 % | +0.09 % / +0.63 % | 46% | 1.45 | 1.5 |  |
| dipp, innehav 15 d, stop 1.5x, mål 3.0R | 674/437 | +0.08 % | +0.65 % | +0.26 % / +0.41 % | 45% | 1.32 | 1.8 | OK |
| dipp, innehav 15 d, stop 2.0x, mål 2.0R | 613/404 | +0.10 % | +0.56 % | +0.30 % / +0.31 % | 51% | 1.25 | 1.5 | OK |
| dipp, innehav 7 d, stop 3.0x, mål 2.0R | 760/510 | -0.24 % | +0.65 % | +0.04 % / +0.54 % | 58% | 1.45 | 0.9 |  |
| dipp, innehav 20 d, stop 3.0x, mål 2.0R | 501/335 | +0.03 % | +0.98 % | +0.20 % / +0.36 % | 58% | 1.39 | 1.7 | OK |
| dipp, innehav 7 d, stop 3.0x, mål 3.0R | 760/510 | -0.25 % | +0.64 % | +0.03 % / +0.51 % | 58% | 1.44 | 0.8 |  |
| dipp, innehav 20 d, stop 3.0x, mål 3.0R | 501/335 | -0.00 % | +1.03 % | +0.11 % / +0.41 % | 58% | 1.42 | 1.7 |  |
| dipp, innehav 20 d, stop 1.5x, mål 2.0R | 644/418 | -0.13 % | +0.71 % | +0.15 % / +0.36 % | 47% | 1.34 | 1.2 |  |
| dipp, innehav 15 d, stop 1.5x, mål 2.0R | 690/445 | +0.02 % | +0.59 % | +0.23 % / +0.26 % | 47% | 1.30 | 1.6 | OK |

## 2. Momentum (bara de som stigit mest)

| Variant | Affärer IS/OOS | Snitt IS | Snitt OOS | Över baslinje IS/OOS | Vinstandel OOS | PF OOS | t | OK |
|---|---|---|---|---|---|---|---|---|
| dipp + topp 20 % momentum (126 d), innehav 20 d, stop 1.5x, mål 2.0R | 132/132 | +0.00 % | +1.19 % | +0.29 % / +0.84 % | 52% | 1.56 | 1.7 | OK |
| dipp + topp 33 % momentum (126 d), innehav 20 d, stop 2.0x, mål 3.0R | 167/167 | +0.14 % | +0.90 % | +0.49 % / +0.55 % | 54% | 1.40 | 1.5 | OK |
| dipp + topp 20 % momentum (126 d), innehav 20 d, stop 2.0x, mål 3.0R | 115/115 | -0.07 % | +1.10 % | +0.28 % / +0.76 % | 57% | 1.51 | 1.3 |  |
| dipp + topp 20 % momentum (63 d), innehav 20 d, stop 1.5x, mål 2.0R | 180/143 | +0.34 % | +0.75 % | +0.63 % / +0.40 % | 45% | 1.31 | 1.6 | OK |
| dipp + topp 20 % momentum (63 d), innehav 20 d, stop 2.0x, mål 3.0R | 157/120 | +0.01 % | +0.97 % | +0.36 % / +0.62 % | 52% | 1.39 | 1.0 | OK |
| dipp + topp 33 % momentum (63 d), innehav 20 d, stop 2.0x, mål 3.0R | 237/191 | -0.25 % | +1.03 % | +0.09 % / +0.69 % | 55% | 1.46 | 1.0 |  |
| dipp + topp 33 % momentum (126 d), innehav 20 d, stop 1.5x, mål 2.0R | 193/200 | -0.05 % | +0.87 % | +0.24 % / +0.53 % | 49% | 1.41 | 1.5 |  |
| dipp + topp 20 % momentum (126 d), innehav 7 d, stop 2.0x, mål 3.0R | 145/152 | -0.00 % | +0.50 % | +0.25 % / +0.50 % | 61% | 1.29 | 0.9 |  |
| dipp + topp 33 % momentum (63 d), innehav 20 d, stop 1.5x, mål 2.0R | 269/224 | -0.05 % | +0.81 % | +0.24 % / +0.46 % | 49% | 1.38 | 1.4 |  |
| dipp + topp 20 % momentum (126 d), innehav 7 d, stop 1.5x, mål 2.0R | 158/159 | -0.20 % | +0.54 % | +0.05 % / +0.46 % | 57% | 1.32 | 0.7 |  |
| dipp + topp 33 % momentum (126 d), innehav 7 d, stop 2.0x, mål 3.0R | 221/235 | -0.15 % | +0.33 % | +0.11 % / +0.33 % | 57% | 1.18 | 0.4 |  |
| dipp + topp 20 % momentum (63 d), innehav 7 d, stop 1.5x, mål 2.0R | 213/165 | +0.02 % | +0.19 % | +0.28 % / +0.10 % | 51% | 1.09 | 0.4 | OK |
| alla upptrend + topp 33 % momentum (63 d), innehav 20 d, stop 1.5x, mål 2.0R | 623/491 | -0.17 % | +0.57 % | +0.12 % / +0.22 % | 46% | 1.28 | 1.0 |  |
| dipp + topp 20 % momentum (63 d), innehav 7 d, stop 2.0x, mål 3.0R | 201/155 | -0.17 % | +0.17 % | +0.08 % / +0.18 % | 54% | 1.08 | -0.1 |  |

## 3. Marknadsfilter (index i upptrend)

| Variant | Affärer IS/OOS | Snitt IS | Snitt OOS | Över baslinje IS/OOS | Vinstandel OOS | PF OOS | t | OK |
|---|---|---|---|---|---|---|---|---|
| dipp + marknaden NEDåt (kontroll), innehav 20 d, stop 2.0x, mål 3.0R | 424/186 | +0.36 % | +1.71 % | +0.71 % / +1.37 % | 61% | 1.92 | 2.9 | OK |
| dipp + marknaden NEDåt (kontroll), innehav 20 d, stop 1.5x, mål 2.0R | 500/211 | +0.20 % | +1.72 % | +0.49 % / +1.37 % | 58% | 2.06 | 3.3 | OK |
| dipp + marknaden NEDåt (kontroll), innehav 7 d, stop 2.0x, mål 3.0R | 603/222 | +0.03 % | +1.54 % | +0.28 % / +1.54 % | 68% | 2.38 | 2.8 | OK |
| dipp + marknaden NEDåt (kontroll), innehav 7 d, stop 1.5x, mål 2.0R | 626/232 | -0.02 % | +1.55 % | +0.23 % / +1.46 % | 66% | 2.43 | 2.9 |  |
| alla upptrend + marknaden NEDåt (kontroll), innehav 20 d, stop 2.0x, mål 3.0R | 730/280 | -0.00 % | +1.61 % | +0.34 % / +1.27 % | 57% | 1.84 | 2.2 |  |
| alla upptrend + marknaden NEDåt (kontroll), innehav 7 d, stop 2.0x, mål 3.0R | 1281/401 | +0.06 % | +1.21 % | +0.32 % / +1.22 % | 64% | 2.05 | 3.3 | OK |
| alla upptrend + marknaden NEDåt (kontroll), innehav 20 d, stop 1.5x, mål 2.0R | 960/351 | +0.03 % | +1.48 % | +0.31 % / +1.13 % | 56% | 1.91 | 2.9 | OK |
| alla upptrend + marknaden NEDåt (kontroll), innehav 7 d, stop 1.5x, mål 2.0R | 1382/431 | -0.02 % | +1.16 % | +0.23 % / +1.08 % | 60% | 1.97 | 2.9 |  |
| dipp + marknaden i upptrend, innehav 7 d, stop 1.5x, mål 2.0R | 282/435 | -0.69 % | -0.08 % | -0.44 % / -0.16 % | 47% | 0.95 | -2.2 |  |
| dipp + marknaden i upptrend, innehav 7 d, stop 2.0x, mål 3.0R | 265/415 | -0.84 % | -0.05 % | -0.58 % / -0.04 % | 51% | 0.97 | -2.0 |  |
| alla upptrend + marknaden i upptrend, innehav 7 d, stop 1.5x, mål 2.0R | 672/1103 | -0.76 % | -0.10 % | -0.51 % / -0.18 % | 46% | 0.94 | -4.0 |  |
| alla upptrend + marknaden i upptrend, innehav 7 d, stop 2.0x, mål 3.0R | 624/1034 | -0.85 % | -0.17 % | -0.59 % / -0.17 % | 48% | 0.90 | -4.3 |  |
| dipp + marknaden i upptrend, innehav 20 d, stop 1.5x, mål 2.0R | 234/344 | -0.84 % | +0.03 % | -0.56 % / -0.31 % | 41% | 1.01 | -1.5 |  |
| dipp + marknaden i upptrend, innehav 20 d, stop 2.0x, mål 3.0R | 211/300 | -1.18 % | +0.26 % | -0.84 % / -0.08 % | 47% | 1.10 | -1.2 |  |

## Sammanfattning

- 1. Längre innehav (dippregeln som den är idag): 7 av 18 varianter klarar OK-kravet.
- 2. Momentum (bara de som stigit mest): 5 av 32 varianter klarar OK-kravet.
- 3. Marknadsfilter (index i upptrend): 5 av 16 varianter klarar OK-kravet.

Många varianter testas, så några klarar kravet av ren slump. Kräv därför att samma idé funkar i flera närliggande varianter.
Underlag, inte personlig rådgivning.