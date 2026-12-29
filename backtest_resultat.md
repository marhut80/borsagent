# Backtest 2 Börsagent – 2026-12-29

Period 2024-03-08 till 2026-12-29, 29 aktier. In-sample till 2025-11-13, out-of-sample därefter.
Köp nästa dags öppning, courtage 0.2% tur och retur.
Kolumnen 'Över baslinje' = snitt per affär minus snittet för att köpa vilken upptrendsdag som helst med samma stop/mål/innehav.
OK = över baslinjen i BÅDA delarna och minst 50 affärer i senare delen. t = t-värde över hela perioden (över ca 2 är bra, men affärerna överlappar så det är optimistiskt).

## 1. Längre innehav (dippregeln som den är idag)

| Variant | Affärer IS/OOS | Snitt IS | Snitt OOS | Över baslinje IS/OOS | Vinstandel OOS | PF OOS | t | OK |
|---|---|---|---|---|---|---|---|---|
| dipp, innehav 15 d, stop 2.0x, mål 3.0R | 312/206 | +0.77 % | +0.59 % | +0.52 % / +0.22 % | 52% | 1.26 | 2.6 | OK |
| dipp, innehav 20 d, stop 1.5x, mål 3.0R | 315/206 | +0.38 % | +1.00 % | +0.29 % / +0.41 % | 48% | 1.47 | 2.4 | OK |
| dipp, innehav 20 d, stop 2.0x, mål 2.0R | 286/188 | +0.53 % | +0.83 % | +0.40 % / +0.28 % | 54% | 1.33 | 2.2 | OK |
| dipp, innehav 15 d, stop 1.5x, mål 3.0R | 345/226 | +0.59 % | +0.72 % | +0.49 % / +0.18 % | 47% | 1.35 | 2.8 | OK |
| dipp, innehav 15 d, stop 3.0x, mål 2.0R | 287/195 | +0.87 % | +0.62 % | +0.59 % / +0.07 % | 57% | 1.26 | 2.6 | OK |
| dipp, innehav 20 d, stop 2.0x, mål 3.0R | 279/185 | +0.49 % | +0.92 % | +0.34 % / +0.30 % | 55% | 1.39 | 2.2 | OK |
| dipp, innehav 15 d, stop 3.0x, mål 3.0R | 287/195 | +0.95 % | +0.63 % | +0.59 % / +0.00 % | 57% | 1.27 | 2.7 | OK |
| dipp, innehav 15 d, stop 1.5x, mål 2.0R | 354/232 | +0.47 % | +0.65 % | +0.47 % / +0.09 % | 49% | 1.33 | 2.6 | OK |
| dipp, innehav 15 d, stop 2.0x, mål 2.0R | 312/206 | +0.72 % | +0.50 % | +0.53 % / +0.01 % | 53% | 1.22 | 2.4 | OK |
| dipp, innehav 7 d, stop 3.0x, mål 2.0R | 378/261 | +0.08 % | +0.58 % | +0.05 % / +0.42 % | 60% | 1.39 | 1.6 | OK |
| dipp, innehav 20 d, stop 3.0x, mål 2.0R | 252/173 | +0.63 % | +1.02 % | +0.21 % / +0.21 % | 60% | 1.42 | 2.4 | OK |
| dipp, innehav 7 d, stop 3.0x, mål 3.0R | 378/261 | +0.09 % | +0.53 % | +0.03 % / +0.37 % | 60% | 1.35 | 1.5 | OK |
| dipp, innehav 20 d, stop 1.5x, mål 2.0R | 330/219 | +0.29 % | +0.73 % | +0.27 % / +0.12 % | 48% | 1.34 | 2.0 | OK |
| dipp, innehav 20 d, stop 3.0x, mål 3.0R | 252/173 | +0.61 % | +1.09 % | +0.10 % / +0.22 % | 60% | 1.45 | 2.4 | OK |

## 2. Momentum (bara de som stigit mest)

| Variant | Affärer IS/OOS | Snitt IS | Snitt OOS | Över baslinje IS/OOS | Vinstandel OOS | PF OOS | t | OK |
|---|---|---|---|---|---|---|---|---|
| dipp + topp 20 % momentum (63 d), innehav 20 d, stop 2.0x, mål 3.0R | 67/60 | +1.75 % | +1.18 % | +1.59 % / +0.56 % | 53% | 1.48 | 2.4 | OK |
| dipp + topp 20 % momentum (63 d), innehav 20 d, stop 1.5x, mål 2.0R | 78/70 | +1.72 % | +0.80 % | +1.70 % / +0.20 % | 44% | 1.31 | 2.5 | OK |
| dipp + topp 20 % momentum (126 d), innehav 20 d, stop 1.5x, mål 2.0R | 62/63 | +1.03 % | +0.97 % | +1.01 % / +0.36 % | 52% | 1.40 | 1.8 | OK |
| dipp + topp 33 % momentum (126 d), innehav 20 d, stop 1.5x, mål 2.0R | 98/106 | +1.05 % | +0.77 % | +1.02 % / +0.16 % | 49% | 1.34 | 2.2 | OK |
| dipp + topp 20 % momentum (126 d), innehav 20 d, stop 2.0x, mål 3.0R | 54/52 | +0.90 % | +1.00 % | +0.75 % / +0.38 % | 58% | 1.40 | 1.4 | OK |
| dipp + topp 33 % momentum (63 d), innehav 20 d, stop 2.0x, mål 3.0R | 109/96 | +0.80 % | +1.03 % | +0.65 % / +0.41 % | 57% | 1.47 | 2.0 | OK |
| dipp + topp 33 % momentum (126 d), innehav 20 d, stop 2.0x, mål 3.0R | 84/91 | +1.11 % | +0.53 % | +0.96 % / -0.09 % | 53% | 1.22 | 1.7 |  |
| dipp + topp 33 % momentum (63 d), innehav 20 d, stop 1.5x, mål 2.0R | 133/117 | +0.54 % | +0.89 % | +0.52 % / +0.29 % | 48% | 1.39 | 1.9 | OK |
| dipp + topp 20 % momentum (126 d), innehav 7 d, stop 1.5x, mål 2.0R | 73/68 | +0.42 % | +0.49 % | +0.46 % / +0.27 % | 59% | 1.25 | 1.1 | OK |
| alla upptrend + topp 20 % momentum (63 d), innehav 20 d, stop 2.0x, mål 3.0R | 163/131 | +0.60 % | +0.90 % | +0.45 % / +0.28 % | 52% | 1.35 | 1.9 | OK |
| dipp + topp 20 % momentum (126 d), innehav 7 d, stop 2.0x, mål 3.0R | 66/62 | +0.56 % | +0.17 % | +0.56 % / +0.07 % | 61% | 1.08 | 0.8 | OK |
| alla upptrend + topp 20 % momentum (63 d), innehav 20 d, stop 1.5x, mål 2.0R | 209/171 | +0.64 % | +0.61 % | +0.62 % / +0.00 % | 46% | 1.29 | 2.3 | OK |
| dipp + topp 33 % momentum (126 d), innehav 7 d, stop 2.0x, mål 3.0R | 104/123 | +0.52 % | +0.19 % | +0.52 % / +0.09 % | 57% | 1.10 | 1.1 | OK |
| dipp + topp 33 % momentum (126 d), innehav 7 d, stop 1.5x, mål 2.0R | 114/130 | +0.38 % | +0.38 % | +0.42 % / +0.16 % | 55% | 1.22 | 1.4 | OK |

## 3. Marknadsfilter (index i upptrend)

| Variant | Affärer IS/OOS | Snitt IS | Snitt OOS | Över baslinje IS/OOS | Vinstandel OOS | PF OOS | t | OK |
|---|---|---|---|---|---|---|---|---|
| dipp + marknaden NEDåt (kontroll), innehav 20 d, stop 2.0x, mål 3.0R | 161/96 | +0.89 % | +1.87 % | +0.73 % / +1.25 % | 65% | 1.94 | 3.0 | OK |
| alla upptrend + marknaden NEDåt (kontroll), innehav 7 d, stop 2.0x, mål 3.0R | 483/216 | +0.16 % | +1.46 % | +0.15 % / +1.36 % | 69% | 2.41 | 3.8 | OK |
| alla upptrend + marknaden NEDåt (kontroll), innehav 20 d, stop 2.0x, mål 3.0R | 277/150 | -0.03 % | +2.23 % | -0.19 % / +1.61 % | 66% | 2.33 | 2.5 |  |
| alla upptrend + marknaden NEDåt (kontroll), innehav 20 d, stop 1.5x, mål 2.0R | 356/173 | +0.32 % | +1.73 % | +0.29 % / +1.12 % | 60% | 2.10 | 3.5 | OK |
| dipp + marknaden NEDåt (kontroll), innehav 20 d, stop 1.5x, mål 2.0R | 192/105 | +0.59 % | +1.45 % | +0.56 % / +0.85 % | 58% | 1.85 | 2.9 | OK |
| dipp + marknaden NEDåt (kontroll), innehav 7 d, stop 2.0x, mål 3.0R | 226/119 | +0.16 % | +1.30 % | +0.16 % / +1.20 % | 69% | 1.96 | 2.3 | OK |
| dipp + marknaden NEDåt (kontroll), innehav 7 d, stop 1.5x, mål 2.0R | 234/123 | +0.03 % | +1.23 % | +0.07 % / +1.01 % | 63% | 1.97 | 2.1 | OK |
| alla upptrend + marknaden NEDåt (kontroll), innehav 7 d, stop 1.5x, mål 2.0R | 520/231 | +0.06 % | +1.18 % | +0.10 % / +0.96 % | 63% | 2.04 | 3.0 | OK |
| alla upptrend + marknaden i upptrend, innehav 7 d, stop 1.5x, mål 2.0R | 518/592 | -0.16 % | -0.04 % | -0.12 % / -0.26 % | 47% | 0.97 | -0.9 |  |
| alla upptrend + marknaden i upptrend, innehav 7 d, stop 2.0x, mål 3.0R | 477/551 | -0.15 % | -0.19 % | -0.15 % / -0.29 % | 48% | 0.89 | -1.4 |  |
| dipp + marknaden i upptrend, innehav 20 d, stop 2.0x, mål 3.0R | 147/163 | +0.20 % | +0.11 % | +0.05 % / -0.51 % | 48% | 1.04 | 0.4 |  |
| alla upptrend + marknaden i upptrend, innehav 20 d, stop 2.0x, mål 3.0R | 279/301 | -0.00 % | +0.24 % | -0.15 % / -0.38 % | 48% | 1.10 | 0.5 |  |
| alla upptrend + marknaden i upptrend, innehav 20 d, stop 1.5x, mål 2.0R | 360/405 | -0.18 % | +0.16 % | -0.20 % / -0.44 % | 43% | 1.08 | 0.0 |  |
| dipp + marknaden i upptrend, innehav 7 d, stop 2.0x, mål 3.0R | 188/220 | -0.24 % | -0.32 % | -0.25 % / -0.42 % | 51% | 0.84 | -1.3 |  |

## Sammanfattning

- 1. Längre innehav (dippregeln som den är idag): 16 av 18 varianter klarar OK-kravet.
- 2. Momentum (bara de som stigit mest): 20 av 32 varianter klarar OK-kravet.
- 3. Marknadsfilter (index i upptrend): 7 av 16 varianter klarar OK-kravet.

Många varianter testas, så några klarar kravet av ren slump. Kräv därför att samma idé funkar i flera närliggande varianter.
Underlag, inte personlig rådgivning.