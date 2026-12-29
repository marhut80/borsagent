# Backtest 2 Börsagent USA – 2026-12-29

Period 2024-03-08 till 2026-12-29, 30 aktier. In-sample till 2025-11-13, out-of-sample därefter.
Köp nästa dags öppning, courtage 1.0% tur och retur.
Kolumnen 'Över baslinje' = snitt per affär minus snittet för att köpa vilken upptrendsdag som helst med samma stop/mål/innehav.
OK = över baslinjen i BÅDA delarna och minst 50 affärer i senare delen. t = t-värde över hela perioden (över ca 2 är bra, men affärerna överlappar så det är optimistiskt).

## 1. Längre innehav (dippregeln som den är idag)

| Variant | Affärer IS/OOS | Snitt IS | Snitt OOS | Över baslinje IS/OOS | Vinstandel OOS | PF OOS | t | OK |
|---|---|---|---|---|---|---|---|---|
| dipp, innehav 7 d, stop 2.0x, mål 2.0R | 393/254 | -0.73 % | -1.01 % | -0.15 % / +0.04 % | 40% | 0.58 | -4.8 |  |
| dipp, innehav 7 d, stop 3.0x, mål 3.0R | 386/246 | -0.72 % | -1.05 % | -0.22 % / +0.11 % | 38% | 0.55 | -4.5 |  |
| dipp, innehav 7 d, stop 3.0x, mål 2.0R | 386/246 | -0.74 % | -1.05 % | -0.21 % / +0.08 % | 38% | 0.55 | -4.6 |  |
| dipp, innehav 7 d, stop 2.0x, mål 3.0R | 393/252 | -0.70 % | -1.11 % | -0.15 % / -0.06 % | 38% | 0.55 | -4.8 |  |
| dipp, innehav 15 d, stop 2.0x, mål 2.0R | 312/191 | -0.60 % | -1.10 % | -0.30 % / -0.01 % | 39% | 0.64 | -3.0 |  |
| dipp, innehav 7 d, stop 1.5x, mål 3.0R | 411/271 | -0.82 % | -1.08 % | -0.28 % / -0.05 % | 38% | 0.56 | -5.6 |  |
| dipp, innehav 7 d, stop 1.5x, mål 2.0R | 411/272 | -0.85 % | -1.16 % | -0.24 % / -0.09 % | 38% | 0.52 | -6.0 |  |
| dipp, innehav 15 d, stop 3.0x, mål 3.0R | 286/170 | -0.27 % | -1.31 % | -0.18 % / -0.21 % | 45% | 0.58 | -2.0 |  |
| dipp, innehav 15 d, stop 2.0x, mål 3.0R | 307/185 | -0.38 % | -1.36 % | -0.26 % / -0.18 % | 38% | 0.56 | -2.7 |  |
| dipp, innehav 15 d, stop 1.5x, mål 3.0R | 333/207 | -0.88 % | -1.40 % | -0.54 % / -0.13 % | 30% | 0.54 | -4.7 |  |
| dipp, innehav 20 d, stop 1.5x, mål 3.0R | 304/188 | -0.96 % | -1.32 % | -0.50 % / -0.17 % | 29% | 0.60 | -4.3 |  |
| dipp, innehav 15 d, stop 3.0x, mål 2.0R | 286/170 | -0.45 % | -1.29 % | -0.34 % / -0.38 % | 45% | 0.59 | -2.4 |  |
| dipp, innehav 15 d, stop 1.5x, mål 2.0R | 343/213 | -1.02 % | -1.30 % | -0.47 % / -0.29 % | 33% | 0.57 | -5.2 |  |
| dipp, innehav 20 d, stop 1.5x, mål 2.0R | 321/199 | -1.04 % | -1.29 % | -0.51 % / -0.27 % | 33% | 0.59 | -4.9 |  |

## 2. Momentum (bara de som stigit mest)

| Variant | Affärer IS/OOS | Snitt IS | Snitt OOS | Över baslinje IS/OOS | Vinstandel OOS | PF OOS | t | OK |
|---|---|---|---|---|---|---|---|---|
| alla upptrend + topp 33 % momentum (63 d), innehav 20 d, stop 2.0x, mål 3.0R | 232/178 | +0.29 % | -1.11 % | +0.39 % / +0.04 % | 35% | 0.69 | -0.8 |  |
| alla upptrend + topp 33 % momentum (63 d), innehav 7 d, stop 2.0x, mål 3.0R | 401/317 | -0.36 % | -0.91 % | +0.19 % / +0.14 % | 41% | 0.62 | -3.1 |  |
| alla upptrend + topp 20 % momentum (63 d), innehav 20 d, stop 2.0x, mål 3.0R | 183/131 | +0.28 % | -1.22 % | +0.38 % / -0.07 % | 37% | 0.67 | -0.7 |  |
| alla upptrend + topp 20 % momentum (63 d), innehav 7 d, stop 1.5x, mål 2.0R | 312/255 | -0.59 % | -0.86 % | +0.03 % / +0.21 % | 38% | 0.64 | -3.5 |  |
| alla upptrend + topp 33 % momentum (63 d), innehav 20 d, stop 1.5x, mål 2.0R | 287/245 | -0.48 % | -0.85 % | +0.06 % / +0.17 % | 36% | 0.73 | -2.4 |  |
| alla upptrend + topp 33 % momentum (63 d), innehav 7 d, stop 1.5x, mål 2.0R | 421/341 | -0.55 % | -0.98 % | +0.07 % / +0.10 % | 38% | 0.59 | -4.5 |  |
| alla upptrend + topp 20 % momentum (63 d), innehav 7 d, stop 2.0x, mål 3.0R | 301/237 | -0.61 % | -0.83 % | -0.07 % / +0.22 % | 40% | 0.67 | -3.1 |  |
| alla upptrend + topp 20 % momentum (63 d), innehav 20 d, stop 1.5x, mål 2.0R | 220/178 | -0.58 % | -0.95 % | -0.05 % / +0.08 % | 37% | 0.72 | -2.3 |  |
| alla upptrend + topp 33 % momentum (126 d), innehav 7 d, stop 1.5x, mål 2.0R | 320/276 | -0.78 % | -0.91 % | -0.16 % / +0.17 % | 38% | 0.62 | -4.4 |  |
| dipp + topp 33 % momentum (63 d), innehav 7 d, stop 2.0x, mål 3.0R | 121/130 | -0.48 % | -1.11 % | +0.06 % / -0.06 % | 39% | 0.57 | -2.4 |  |
| alla upptrend + topp 20 % momentum (126 d), innehav 7 d, stop 2.0x, mål 3.0R | 226/191 | -0.48 % | -1.23 % | +0.07 % / -0.18 % | 40% | 0.56 | -3.0 |  |
| dipp + topp 20 % momentum (126 d), innehav 20 d, stop 2.0x, mål 3.0R | 56/46 | +0.69 % | -2.07 % | +0.79 % / -0.92 % | 33% | 0.48 | -0.7 |  |
| alla upptrend + topp 20 % momentum (126 d), innehav 7 d, stop 1.5x, mål 2.0R | 237/202 | -0.79 % | -1.11 % | -0.18 % / -0.04 % | 37% | 0.58 | -3.9 |  |
| dipp + topp 33 % momentum (126 d), innehav 20 d, stop 2.0x, mål 3.0R | 82/70 | +0.14 % | -1.70 % | +0.25 % / -0.55 % | 34% | 0.54 | -1.1 |  |

## 3. Marknadsfilter (index i upptrend)

| Variant | Affärer IS/OOS | Snitt IS | Snitt OOS | Över baslinje IS/OOS | Vinstandel OOS | PF OOS | t | OK |
|---|---|---|---|---|---|---|---|---|
| alla upptrend + marknaden NEDåt (kontroll), innehav 20 d, stop 2.0x, mål 3.0R | 305/194 | -0.17 % | -0.73 % | -0.07 % / +0.42 % | 40% | 0.77 | -1.3 |  |
| alla upptrend + marknaden NEDåt (kontroll), innehav 7 d, stop 2.0x, mål 3.0R | 519/317 | -0.60 % | -0.74 % | -0.06 % / +0.30 % | 40% | 0.67 | -4.1 |  |
| alla upptrend + marknaden NEDåt (kontroll), innehav 7 d, stop 1.5x, mål 2.0R | 545/343 | -0.62 % | -0.87 % | -0.01 % / +0.21 % | 38% | 0.61 | -5.1 |  |
| alla upptrend + marknaden NEDåt (kontroll), innehav 20 d, stop 1.5x, mål 2.0R | 381/248 | -0.53 % | -0.94 % | +0.00 % / +0.09 % | 37% | 0.68 | -3.1 |  |
| dipp + marknaden i upptrend, innehav 20 d, stop 2.0x, mål 3.0R | 141/109 | +0.63 % | -1.87 % | +0.73 % / -0.72 % | 32% | 0.49 | -1.0 |  |
| dipp + marknaden i upptrend, innehav 7 d, stop 2.0x, mål 3.0R | 201/144 | -0.06 % | -1.58 % | +0.48 % / -0.53 % | 33% | 0.40 | -2.9 |  |
| dipp + marknaden NEDåt (kontroll), innehav 7 d, stop 2.0x, mål 3.0R | 205/158 | -1.20 % | -0.55 % | -0.66 % / +0.50 % | 41% | 0.72 | -4.1 |  |
| alla upptrend + marknaden i upptrend, innehav 7 d, stop 1.5x, mål 2.0R | 528/416 | -0.65 % | -1.29 % | -0.03 % / -0.21 % | 33% | 0.46 | -7.0 |  |
| dipp + marknaden NEDåt (kontroll), innehav 7 d, stop 1.5x, mål 2.0R | 217/163 | -1.32 % | -0.64 % | -0.70 % / +0.43 % | 40% | 0.68 | -5.0 |  |
| alla upptrend + marknaden i upptrend, innehav 7 d, stop 2.0x, mål 3.0R | 495/391 | -0.50 % | -1.40 % | +0.04 % / -0.35 % | 38% | 0.44 | -5.9 |  |
| dipp + marknaden i upptrend, innehav 7 d, stop 1.5x, mål 2.0R | 206/156 | -0.26 % | -1.75 % | +0.36 % / -0.68 % | 30% | 0.37 | -4.0 |  |
| alla upptrend + marknaden i upptrend, innehav 20 d, stop 2.0x, mål 3.0R | 264/216 | +0.04 % | -1.62 % | +0.15 % / -0.47 % | 32% | 0.57 | -2.1 |  |
| alla upptrend + marknaden i upptrend, innehav 20 d, stop 1.5x, mål 2.0R | 348/298 | -0.42 % | -1.48 % | +0.12 % / -0.46 % | 34% | 0.54 | -4.3 |  |
| dipp + marknaden i upptrend, innehav 20 d, stop 1.5x, mål 2.0R | 163/127 | -0.31 % | -1.94 % | +0.22 % / -0.92 % | 31% | 0.45 | -3.3 |  |

## Sammanfattning

- 1. Längre innehav (dippregeln som den är idag): 0 av 18 varianter klarar OK-kravet.
- 2. Momentum (bara de som stigit mest): 0 av 32 varianter klarar OK-kravet.
- 3. Marknadsfilter (index i upptrend): 0 av 16 varianter klarar OK-kravet.

Många varianter testas, så några klarar kravet av ren slump. Kräv därför att samma idé funkar i flera närliggande varianter.
Underlag, inte personlig rådgivning.