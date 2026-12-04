# Photon slingshot test 1: results (2026-12-03)

Plan, data and rule: `TESTS.md`.

## Result
**No pair of images meets the rule written beforehand** (TESTS.md, commit 4b98c54): rule hits = none.
No path-dependent, achromatic frequency shift is detected between the four images.

How tight, from the narrow [O III] 5007 line (FIT estimator, the one that passes its injection test):
* among images E, S, W, both epochs: every offset is within 16 km/s, |Δν/ν| ≲ 5×10⁻⁵;
* including image N: up to 66 km/s, |Δν/ν| ≲ 2×10⁻⁴ (see N below).
These are the largest values seen, not a formal confidence limit. The predicted general-relativity effects (≈ 5×10⁻⁷ moving lens, 7×10⁻¹¹ per year of extra path) are far below this and are **not tested**.
Not tested at all: a shift identical on all four paths; the J_red/J_blue term (no numerical definition for a lens exists).

## Offsets, km/s (positive: the second image's line is redder); total error = statistical ⊕ systematic
| epoch | line | estimator | N→E | N→S | N→W | E→S | E→W | S→W |
|---|---|---|---|---|---|---|---|---|
| 2022-10-13 | Hbeta | XC | +211 ± 51 | +59 ± 72 | -78 ± 73 | -83 ± 164 | -154 ± 54 | -81 ± 53 |
| 2022-10-13 | Hbeta | FIT | +318 ± 47 | +198 ± 39 | +107 ± 61 | -120 ± 39 | -210 ± 52 | -90 ± 57 |
| 2022-10-13 | OIII5007 | XC | +35 ± 38 | +51 ± 41 | +34 ± 40 | +54 ± 44 | +37 ± 42 | +24 ± 43 |
| 2022-10-13 | OIII5007 | FIT | +7 ± 140 | +2 ± 138 | -9 ± 203 | -5 ± 5 | -16 ± 158 | -11 ± 158 |
| 2022-10-13 | Halpha | XC | +84 ± 10 | +96 ± 10 | +10 ± 18 | -9 ± 9 | -109 ± 24 | -124 ± 18 |
| 2022-10-13 | Halpha | FIT | -1 ± 13 | -79 ± 22 | -165 ± 17 | -78 ± 22 | -164 ± 16 | -86 ± 24 |
| 2023-01-01 | Hbeta | XC | +137 ± 83 | +242 ± 103 | +73 ± 99 | +100 ± 69 | -38 ± 89 | -90 ± 85 |
| 2023-01-01 | Hbeta | FIT | fit failed | fit failed | fit failed | -33 ± 26 | -206 ± 57 | -173 ± 66 |
| 2023-01-01 | OIII5007 | XC | +40 ± 44 | +53 ± 41 | +59 ± 41 | +52 ± 48 | +58 ± 48 | +52 ± 44 |
| 2023-01-01 | OIII5007 | FIT | +55 ± 13 | +60 ± 13 | +66 ± 13 | +5 ± 3 | +11 ± 3 | +6 ± 3 |
| 2023-01-01 | Halpha | XC | +139 ± 20 | +100 ± 9 | +38 ± 15 | -26 ± 14 | -133 ± 29 | -106 ± 16 |
| 2023-01-01 | Halpha | FIT | +57 ± 39 | +16 ± 35 | -77 ± 42 | -41 ± 27 | -134 ± 35 | -93 ± 19 |

## Injection control (a known shift applied to image N's profile, then recovered, km/s)
| line | estimator | +200 | -200 | +50 | -50 | +10 | -10 |
|---|---|---|---|---|---|---|---|
| Hbeta (2022-10-13) | XC | +183 | -201 | +36 | -54 | +1 | -14 |
| Hbeta (2023-01-01) | XC | +150 | -223 | +7 | -80 | -23 | -38 |
| Hbeta (2022-10-13) | FIT | +204 | -198 | +55 | -48 | +9 | -9 |
| Hbeta (2023-01-01) | FIT | +nan | +nan | +nan | +nan | +nan | +nan |
| OIII5007 (2022-10-13) | XC | +228 | -160 | +84 | -10 | +48 | +32 |
| OIII5007 (2023-01-01) | XC | +221 | -175 | +73 | -24 | +36 | +18 |
| OIII5007 (2022-10-13) | FIT | +193 | -207 | +43 | -48 | +8 | -9 |
| OIII5007 (2023-01-01) | FIT | +198 | -200 | +48 | -49 | +9 | -9 |
| Halpha (2022-10-13) | XC | +170 | -214 | +26 | -69 | -11 | -29 |
| Halpha (2023-01-01) | XC | +179 | -210 | +32 | -65 | -6 | -24 |
| Halpha (2022-10-13) | FIT | +205 | -208 | +27 | -76 | +5 | -7 |
| Halpha (2023-01-01) | FIT | +207 | -156 | +76 | -28 | +58 | -6 |

* FIT recovers [O III] to a few km/s. **XC fails on [O III]** (+10 returns +48 / more), so its [O III] row is not usable.
* On the broad lines both estimators are off by up to ~25 km/s for small shifts.

## What was seen and traced (after the first run; `diagnose.py`, `out/diagnose.log`)
1. **Broad lines differ between images, narrow lines do not.** E→W by FIT: Hβ −210 / −206, Hα −164 / −134 (2022 / 2023), but [O III] −16 / +11. A frequency shift from the path would move every line equally, so this is not the slingshot signature.
   Differences in broad lines between lensed images are a known effect (microlensing of the broad-line region); that explanation is not tested here.
2. **Image N's [O III] in 2023 has a different shape:** the blue wing is weak and the red edge sits blueward, while the peak coincides (`figs/lines_2023-01-01.png`). Its fitted offset changes with aperture radius (+44 to +80 km/s) and is not seen in 2022 (+7). Cause not established.
3. **The 2022 [O III] FIT errors of 140–200 km/s are fitter failures**, not noise: at (r=1.5, width 0.8) and (r=3.0, width 0.8) one fit jumps by −500 / −590 km/s. They stay in the systematic error as the rule was written. Without them the E, S, W offsets would be 5–19 km/s.
4. **Between the epochs E→W changes sign** (−16 to +11 km/s) with statistical errors of a few km/s: the real floor of this method is tens of km/s.
5. **Hβ of image N, 2023: the line fit returns no value.** No planes are lost to bad pixels; the profile is noisy near 4830–4845 Å. Not resolved further.

## Reproduce
`BulletCluster/.venv/bin/python slingshot/he0435_slingshot.py`, then `diagnose.py`, `make_results.py`. numpy 2.5.5, scipy 1.18.1, astropy 8.0.3. Random seed 1198. Cubes are read, never written.
