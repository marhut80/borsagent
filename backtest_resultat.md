# Backtest 2 Börsagent – 2026-12-29

Period 2024-03-08 till 2026-12-29, 30 aktier. In-sample till 2025-11-13, out-of-sample därefter.
Köp nästa dags öppning, courtage 0.2% tur och retur.
Kolumnen 'Över baslinje' = snitt per affär minus snittet för att köpa vilken upptrendsdag som helst med samma stop/mål/innehav.
OK = över baslinjen i BÅDA delarna och minst 50 affärer i senare delen. t = t-värde över hela perioden (över ca 2 är bra, men affärerna överlappar så det är optimistiskt).

## 1. Längre innehav (dippregeln som den är idag)

| Variant | Affärer IS/OOS | Snitt IS | Snitt OOS | Över baslinje IS/OOS | Vinstandel OOS | PF OOS | t | OK |
|---|---|---|---|---|---|---|---|---|
| dipp, innehav 15 d, stop 2.0x, mål 3.0R | 317/214 | +0.79 % | +0.51 % | +0.50 % / +0.18 % | 51% | 1.22 | 2.6 | OK |
| dipp, innehav 20 d, stop 1.5x, mål 3.0R | 319/214 | +0.41 % | +0.93 % | +0.26 % / +0.42 % | 47% | 1.43 | 2.4 | OK |
| dipp, innehav 20 d, stop 2.0x, mål 2.0R | 290/195 | +0.54 % | +0.77 % | +0.36 % / +0.29 % | 53% | 1.31 | 2.2 | OK |
| dipp, innehav 15 d, stop 3.0x, mål 2.0R | 292/202 | +0.90 % | +0.55 % | +0.58 % / +0.07 % | 56% | 1.24 | 2.6 | OK |
| dipp, innehav 20 d, stop 2.0x, mål 3.0R | 283/192 | +0.53 % | +0.85 % | +0.33 % / +0.26 % | 54% | 1.36 | 2.2 | OK |
| dipp, innehav 15 d, stop 1.5x, mål 3.0R | 350/235 | +0.61 % | +0.62 % | +0.46 % / +0.14 % | 46% | 1.31 | 2.7 | OK |
| dipp, innehav 15 d, stop 3.0x, mål 3.0R | 292/202 | +0.95 % | +0.58 % | +0.59 % / -0.01 % | 56% | 1.25 | 2.7 |  |
| dipp, innehav 15 d, stop 1.5x, mål 2.0R | 359/241 | +0.48 % | +0.59 % | +0.44 % / +0.07 % | 48% | 1.30 | 2.5 | OK |
| dipp, innehav 15 d, stop 2.0x, mål 2.0R | 317/214 | +0.72 % | +0.42 % | +0.48 % / -0.01 % | 52% | 1.19 | 2.4 |  |
| dipp, innehav 7 d, stop 3.0x, mål 2.0R | 384/272 | +0.10 % | +0.55 % | +0.06 % / +0.41 % | 59% | 1.37 | 1.6 | OK |
| dipp, innehav 7 d, stop 3.0x, mål 3.0R | 384/272 | +0.10 % | +0.51 % | +0.04 % / +0.36 % | 59% | 1.34 | 1.6 | OK |
| dipp, innehav 20 d, stop 3.0x, mål 2.0R | 256/179 | +0.67 % | +0.91 % | +0.22 % / +0.17 % | 59% | 1.37 | 2.4 | OK |
| dipp, innehav 20 d, stop 1.5x, mål 2.0R | 334/227 | +0.30 % | +0.66 % | +0.25 % / +0.12 % | 48% | 1.31 | 2.0 | OK |
| dipp, innehav 20 d, stop 3.0x, mål 3.0R | 256/179 | +0.67 % | +1.00 % | +0.14 % / +0.19 % | 59% | 1.41 | 2.4 | OK |

## 2. Momentum (bara de som stigit mest)

| Variant | Affärer IS/OOS | Snitt IS | Snitt OOS | Över baslinje IS/OOS | Vinstandel OOS | PF OOS | t | OK |
|---|---|---|---|---|---|---|---|---|
| dipp + topp 20 % momentum (63 d), innehav 20 d, stop 2.0x, mål 3.0R | 76/70 | +1.51 % | +1.64 % | +1.32 % / +1.06 % | 57% | 1.73 | 2.7 | OK |
| dipp + topp 20 % momentum (63 d), innehav 20 d, stop 1.5x, mål 2.0R | 89/85 | +1.34 % | +0.75 % | +1.29 % / +0.22 % | 45% | 1.30 | 2.3 | OK |
| dipp + topp 20 % momentum (126 d), innehav 20 d, stop 1.5x, mål 2.0R | 69/74 | +1.16 % | +0.84 % | +1.11 % / +0.30 % | 49% | 1.34 | 1.9 | OK |
| dipp + topp 33 % momentum (126 d), innehav 20 d, stop 1.5x, mål 2.0R | 98/108 | +1.03 % | +0.81 % | +0.98 % / +0.27 % | 50% | 1.36 | 2.3 | OK |
| dipp + topp 20 % momentum (126 d), innehav 7 d, stop 2.0x, mål 3.0R | 74/78 | +0.90 % | +0.30 % | +0.87 % / +0.22 % | 60% | 1.15 | 1.4 | OK |
| dipp + topp 33 % momentum (126 d), innehav 20 d, stop 2.0x, mål 3.0R | 84/93 | +1.16 % | +0.63 % | +0.96 % / +0.05 % | 54% | 1.27 | 1.9 | OK |
| dipp + topp 33 % momentum (63 d), innehav 20 d, stop 2.0x, mål 3.0R | 110/96 | +0.60 % | +1.05 % | +0.41 % / +0.46 % | 57% | 1.47 | 1.8 | OK |
| dipp + topp 20 % momentum (126 d), innehav 20 d, stop 2.0x, mål 3.0R | 60/62 | +0.87 % | +0.75 % | +0.68 % / +0.17 % | 56% | 1.30 | 1.4 | OK |
| dipp + topp 20 % momentum (126 d), innehav 7 d, stop 1.5x, mål 2.0R | 82/86 | +0.64 % | +0.40 % | +0.65 % / +0.19 % | 55% | 1.20 | 1.4 | OK |
| dipp + topp 33 % momentum (63 d), innehav 20 d, stop 1.5x, mål 2.0R | 131/117 | +0.49 % | +0.90 % | +0.44 % / +0.36 % | 48% | 1.39 | 1.9 | OK |
| dipp + topp 20 % momentum (63 d), innehav 7 d, stop 2.0x, mål 3.0R | 101/86 | +0.74 % | +0.18 % | +0.71 % / +0.10 % | 53% | 1.08 | 1.3 | OK |
| dipp + topp 33 % momentum (126 d), innehav 7 d, stop 2.0x, mål 3.0R | 103/126 | +0.66 % | +0.20 % | +0.63 % / +0.11 % | 57% | 1.11 | 1.3 | OK |
| dipp + topp 20 % momentum (63 d), innehav 7 d, stop 1.5x, mål 2.0R | 106/93 | +0.65 % | +0.21 % | +0.66 % / +0.01 % | 48% | 1.10 | 1.3 | OK |
| dipp + topp 33 % momentum (126 d), innehav 7 d, stop 1.5x, mål 2.0R | 113/133 | +0.44 % | +0.40 % | +0.46 % / +0.20 % | 55% | 1.23 | 1.5 | OK |

## 3. Marknadsfilter (index i upptrend)

| Variant | Affärer IS/OOS | Snitt IS | Snitt OOS | Över baslinje IS/OOS | Vinstandel OOS | PF OOS | t | OK |
|---|---|---|---|---|---|---|---|---|
| dipp + marknaden NEDåt (kontroll), innehav 20 d, stop 2.0x, mål 3.0R | 166/103 | +0.73 % | +1.97 % | +0.54 % / +1.39 % | 64% | 1.99 | 2.9 | OK |
| dipp + marknaden NEDåt (kontroll), innehav 20 d, stop 1.5x, mål 2.0R | 198/114 | +0.53 % | +1.57 % | +0.47 % / +1.04 % | 58% | 1.93 | 3.0 | OK |
| alla upptrend + marknaden NEDåt (kontroll), innehav 7 d, stop 2.0x, mål 3.0R | 509/227 | +0.01 % | +1.47 % | -0.02 % / +1.39 % | 68% | 2.38 | 3.1 |  |
| alla upptrend + marknaden NEDåt (kontroll), innehav 20 d, stop 2.0x, mål 3.0R | 296/157 | -0.08 % | +2.21 % | -0.28 % / +1.63 % | 65% | 2.32 | 2.4 |  |
| dipp + marknaden NEDåt (kontroll), innehav 7 d, stop 2.0x, mål 3.0R | 236/128 | +0.09 % | +1.35 % | +0.06 % / +1.27 % | 68% | 2.02 | 2.2 | OK |
| alla upptrend + marknaden NEDåt (kontroll), innehav 20 d, stop 1.5x, mål 2.0R | 381/186 | +0.19 % | +1.55 % | +0.13 % / +1.01 % | 58% | 1.94 | 3.0 | OK |
| dipp + marknaden NEDåt (kontroll), innehav 7 d, stop 1.5x, mål 2.0R | 245/133 | +0.04 % | +1.05 % | +0.06 % / +0.85 % | 61% | 1.78 | 1.9 | OK |
| alla upptrend + marknaden NEDåt (kontroll), innehav 7 d, stop 1.5x, mål 2.0R | 550/246 | +0.01 % | +0.99 % | +0.03 % / +0.79 % | 61% | 1.79 | 2.4 | OK |
| dipp + marknaden i upptrend, innehav 20 d, stop 2.0x, mål 3.0R | 144/167 | +0.20 % | +0.21 % | +0.01 % / -0.37 % | 49% | 1.08 | 0.6 |  |
| alla upptrend + marknaden i upptrend, innehav 7 d, stop 1.5x, mål 2.0R | 518/609 | -0.13 % | -0.05 % | -0.12 % / -0.25 % | 47% | 0.97 | -0.8 |  |
| alla upptrend + marknaden i upptrend, innehav 7 d, stop 2.0x, mål 3.0R | 475/567 | -0.13 % | -0.26 % | -0.16 % / -0.35 % | 47% | 0.85 | -1.6 |  |
| alla upptrend + marknaden i upptrend, innehav 20 d, stop 2.0x, mål 3.0R | 282/310 | -0.04 % | +0.21 % | -0.24 % / -0.37 % | 47% | 1.09 | 0.4 |  |
| dipp + marknaden i upptrend, innehav 7 d, stop 2.0x, mål 3.0R | 182/229 | -0.21 % | -0.32 % | -0.24 % / -0.40 % | 52% | 0.84 | -1.2 |  |
| alla upptrend + marknaden i upptrend, innehav 20 d, stop 1.5x, mål 2.0R | 353/419 | -0.23 % | +0.14 % | -0.28 % / -0.39 % | 43% | 1.07 | -0.2 |  |

## Sammanfattning

- 1. Längre innehav (dippregeln som den är idag): 13 av 18 varianter klarar OK-kravet.
- 2. Momentum (bara de som stigit mest): 18 av 32 varianter klarar OK-kravet.
- 3. Marknadsfilter (index i upptrend): 6 av 16 varianter klarar OK-kravet.

Många varianter testas, så några klarar kravet av ren slump. Kräv därför att samma idé funkar i flera närliggande varianter.
Underlag, inte personlig rådgivning.