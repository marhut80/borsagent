# Backtest 2 Börsagent – 2026-12-23

Period 2024-03-06 till 2026-12-23, 30 aktier. In-sample till 2025-11-11, out-of-sample därefter.
Köp nästa dags öppning, courtage 0.2% tur och retur.
Kolumnen 'Över baslinje' = snitt per affär minus snittet för att köpa vilken upptrendsdag som helst med samma stop/mål/innehav.
OK = över baslinjen i BÅDA delarna och minst 50 affärer i senare delen. t = t-värde över hela perioden (över ca 2 är bra, men affärerna överlappar så det är optimistiskt).

## 1. Längre innehav (dippregeln som den är idag)

| Variant | Affärer IS/OOS | Snitt IS | Snitt OOS | Över baslinje IS/OOS | Vinstandel OOS | PF OOS | t | OK |
|---|---|---|---|---|---|---|---|---|
| dipp, innehav 15 d, stop 3.0x, mål 2.0R | 290/202 | +0.88 % | +0.55 % | +0.54 % / +0.14 % | 55% | 1.23 | 2.5 | OK |
| dipp, innehav 15 d, stop 2.0x, mål 3.0R | 314/215 | +0.79 % | +0.49 % | +0.46 % / +0.21 % | 51% | 1.21 | 2.5 | OK |
| dipp, innehav 20 d, stop 1.5x, mål 3.0R | 317/215 | +0.38 % | +0.91 % | +0.18 % / +0.45 % | 47% | 1.42 | 2.3 | OK |
| dipp, innehav 20 d, stop 2.0x, mål 2.0R | 288/196 | +0.51 % | +0.75 % | +0.28 % / +0.34 % | 53% | 1.30 | 2.1 | OK |
| dipp, innehav 15 d, stop 1.5x, mål 3.0R | 347/236 | +0.60 % | +0.60 % | +0.40 % / +0.17 % | 46% | 1.30 | 2.6 | OK |
| dipp, innehav 15 d, stop 3.0x, mål 3.0R | 290/202 | +0.91 % | +0.58 % | +0.53 % / +0.04 % | 56% | 1.25 | 2.6 | OK |
| dipp, innehav 20 d, stop 2.0x, mål 3.0R | 281/193 | +0.50 % | +0.82 % | +0.20 % / +0.31 % | 53% | 1.35 | 2.1 | OK |
| dipp, innehav 15 d, stop 1.5x, mål 2.0R | 356/242 | +0.47 % | +0.58 % | +0.38 % / +0.11 % | 48% | 1.29 | 2.5 | OK |
| dipp, innehav 15 d, stop 2.0x, mål 2.0R | 314/215 | +0.72 % | +0.41 % | +0.42 % / +0.03 % | 52% | 1.18 | 2.3 | OK |
| dipp, innehav 7 d, stop 3.0x, mål 2.0R | 382/272 | +0.09 % | +0.52 % | -0.07 % / +0.45 % | 58% | 1.34 | 1.5 |  |
| dipp, innehav 20 d, stop 1.5x, mål 2.0R | 331/228 | +0.29 % | +0.65 % | +0.19 % / +0.16 % | 47% | 1.30 | 1.9 | OK |
| dipp, innehav 7 d, stop 3.0x, mål 3.0R | 382/272 | +0.09 % | +0.47 % | -0.10 % / +0.40 % | 58% | 1.31 | 1.5 |  |
| dipp, innehav 20 d, stop 3.0x, mål 2.0R | 255/179 | +0.60 % | +0.91 % | +0.04 % / +0.23 % | 59% | 1.37 | 2.3 | OK |
| dipp, innehav 20 d, stop 3.0x, mål 3.0R | 255/179 | +0.56 % | +1.00 % | -0.05 % / +0.26 % | 59% | 1.41 | 2.2 |  |

## 2. Momentum (bara de som stigit mest)

| Variant | Affärer IS/OOS | Snitt IS | Snitt OOS | Över baslinje IS/OOS | Vinstandel OOS | PF OOS | t | OK |
|---|---|---|---|---|---|---|---|---|
| dipp + topp 20 % momentum (63 d), innehav 20 d, stop 2.0x, mål 3.0R | 78/70 | +1.37 % | +1.64 % | +1.07 % / +1.12 % | 57% | 1.72 | 2.6 | OK |
| dipp + topp 20 % momentum (63 d), innehav 20 d, stop 1.5x, mål 2.0R | 91/85 | +1.23 % | +0.76 % | +1.14 % / +0.26 % | 45% | 1.30 | 2.2 | OK |
| dipp + topp 20 % momentum (126 d), innehav 20 d, stop 1.5x, mål 2.0R | 69/74 | +1.16 % | +0.83 % | +1.06 % / +0.34 % | 49% | 1.33 | 1.9 | OK |
| dipp + topp 33 % momentum (126 d), innehav 20 d, stop 1.5x, mål 2.0R | 98/107 | +1.03 % | +0.80 % | +0.94 % / +0.31 % | 50% | 1.35 | 2.3 | OK |
| dipp + topp 20 % momentum (126 d), innehav 7 d, stop 2.0x, mål 3.0R | 74/77 | +0.87 % | +0.30 % | +0.75 % / +0.26 % | 60% | 1.15 | 1.4 | OK |
| dipp + topp 33 % momentum (126 d), innehav 20 d, stop 2.0x, mål 3.0R | 84/92 | +1.15 % | +0.62 % | +0.86 % / +0.10 % | 53% | 1.26 | 1.8 | OK |
| dipp + topp 20 % momentum (126 d), innehav 20 d, stop 2.0x, mål 3.0R | 60/62 | +0.92 % | +0.74 % | +0.63 % / +0.22 % | 56% | 1.30 | 1.4 | OK |
| dipp + topp 20 % momentum (126 d), innehav 7 d, stop 1.5x, mål 2.0R | 81/86 | +0.65 % | +0.36 % | +0.63 % / +0.18 % | 53% | 1.18 | 1.3 | OK |
| dipp + topp 33 % momentum (63 d), innehav 20 d, stop 1.5x, mål 2.0R | 132/118 | +0.46 % | +0.86 % | +0.37 % / +0.37 % | 47% | 1.38 | 1.8 | OK |
| dipp + topp 33 % momentum (63 d), innehav 20 d, stop 2.0x, mål 3.0R | 111/97 | +0.56 % | +0.98 % | +0.26 % / +0.47 % | 57% | 1.44 | 1.7 | OK |
| dipp + topp 33 % momentum (126 d), innehav 7 d, stop 2.0x, mål 3.0R | 103/124 | +0.64 % | +0.19 % | +0.52 % / +0.15 % | 56% | 1.10 | 1.3 | OK |
| dipp + topp 20 % momentum (63 d), innehav 7 d, stop 2.0x, mål 3.0R | 103/86 | +0.64 % | +0.19 % | +0.52 % / +0.15 % | 53% | 1.08 | 1.1 | OK |
| dipp + topp 33 % momentum (126 d), innehav 7 d, stop 1.5x, mål 2.0R | 112/132 | +0.44 % | +0.38 % | +0.43 % / +0.20 % | 54% | 1.21 | 1.4 | OK |
| dipp + topp 20 % momentum (63 d), innehav 7 d, stop 1.5x, mål 2.0R | 108/93 | +0.57 % | +0.22 % | +0.55 % / +0.04 % | 48% | 1.10 | 1.2 | OK |

## 3. Marknadsfilter (index i upptrend)

| Variant | Affärer IS/OOS | Snitt IS | Snitt OOS | Över baslinje IS/OOS | Vinstandel OOS | PF OOS | t | OK |
|---|---|---|---|---|---|---|---|---|
| dipp + marknaden NEDåt (kontroll), innehav 20 d, stop 2.0x, mål 3.0R | 164/103 | +0.67 % | +1.98 % | +0.38 % / +1.46 % | 64% | 2.00 | 2.8 | OK |
| dipp + marknaden NEDåt (kontroll), innehav 20 d, stop 1.5x, mål 2.0R | 195/114 | +0.51 % | +1.58 % | +0.42 % / +1.09 % | 58% | 1.93 | 3.0 | OK |
| alla upptrend + marknaden NEDåt (kontroll), innehav 7 d, stop 2.0x, mål 3.0R | 514/227 | +0.20 % | +1.45 % | +0.08 % / +1.41 % | 68% | 2.36 | 3.9 | OK |
| alla upptrend + marknaden NEDåt (kontroll), innehav 20 d, stop 2.0x, mål 3.0R | 297/157 | +0.02 % | +2.19 % | -0.27 % / +1.67 % | 65% | 2.30 | 2.6 |  |
| dipp + marknaden NEDåt (kontroll), innehav 7 d, stop 2.0x, mål 3.0R | 233/128 | +0.07 % | +1.36 % | -0.05 % / +1.32 % | 68% | 2.03 | 2.2 |  |
| alla upptrend + marknaden NEDåt (kontroll), innehav 20 d, stop 1.5x, mål 2.0R | 387/186 | +0.22 % | +1.53 % | +0.12 % / +1.04 % | 58% | 1.93 | 3.0 | OK |
| dipp + marknaden NEDåt (kontroll), innehav 7 d, stop 1.5x, mål 2.0R | 242/133 | +0.02 % | +1.06 % | +0.01 % / +0.88 % | 61% | 1.79 | 1.9 | OK |
| alla upptrend + marknaden NEDåt (kontroll), innehav 7 d, stop 1.5x, mål 2.0R | 554/246 | +0.08 % | +0.97 % | +0.06 % / +0.80 % | 61% | 1.78 | 2.6 | OK |
| dipp + marknaden i upptrend, innehav 20 d, stop 2.0x, mål 3.0R | 145/168 | +0.24 % | +0.20 % | -0.05 % / -0.32 % | 49% | 1.08 | 0.6 |  |
| alla upptrend + marknaden i upptrend, innehav 7 d, stop 1.5x, mål 2.0R | 511/610 | -0.10 % | -0.08 % | -0.12 % / -0.25 % | 46% | 0.95 | -0.8 |  |
| alla upptrend + marknaden i upptrend, innehav 7 d, stop 2.0x, mål 3.0R | 470/567 | -0.04 % | -0.31 % | -0.16 % / -0.35 % | 47% | 0.82 | -1.5 |  |
| dipp + marknaden i upptrend, innehav 7 d, stop 2.0x, mål 3.0R | 182/229 | -0.15 % | -0.35 % | -0.26 % / -0.39 % | 51% | 0.83 | -1.2 |  |
| dipp + marknaden i upptrend, innehav 7 d, stop 1.5x, mål 2.0R | 198/240 | -0.17 % | -0.32 % | -0.18 % / -0.49 % | 45% | 0.84 | -1.3 |  |
| alla upptrend + marknaden i upptrend, innehav 20 d, stop 1.5x, mål 2.0R | 343/418 | -0.23 % | +0.10 % | -0.33 % / -0.39 % | 42% | 1.05 | -0.3 |  |

## Sammanfattning

- 1. Längre innehav (dippregeln som den är idag): 11 av 18 varianter klarar OK-kravet.
- 2. Momentum (bara de som stigit mest): 18 av 32 varianter klarar OK-kravet.
- 3. Marknadsfilter (index i upptrend): 6 av 16 varianter klarar OK-kravet.

Många varianter testas, så några klarar kravet av ren slump. Kräv därför att samma idé funkar i flera närliggande varianter.
Underlag, inte personlig rådgivning.