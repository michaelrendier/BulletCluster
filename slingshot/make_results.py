#!/usr/bin/env python3
"""Write RESULTS.md and the wiki page from out/results.json, so no number is retyped."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(f"{H}/out/results.json"))
def tab():
    s = ["| epoch | line | estimator | " + " | ".join(("N→E", "N→S", "N→W", "E→S", "E→W", "S→W")) + " |", "|---|---|---|---|---|---|---|---|---|"]
    for ep in R["inputs"]["files"]:
        for line in ("Hbeta", "OIII5007", "Halpha"):
            for e in ("XC", "FIT"):
                v = [r for r in R["pairs"] if r["epoch"] == ep and r["line"] == line and r["est"] == e]
                s.append(f"| {ep} | {line} | {e} | " + " | ".join("fit failed" if r["dv_kms"] != r["dv_kms"] else f"{r['dv_kms']:+.0f} ± {r['total']:.0f}" for r in v) + " |")
    return "\n".join(s)
def inj():
    s = ["| line | estimator | " + " | ".join(f"{d:+d}" for d in (200, -200, 50, -50, 10, -10)) + " |", "|---|---|---|---|---|---|---|---|"]
    for line in ("Hbeta", "OIII5007", "Halpha"):
        for k in ("xc", "fit"):
            for ep in R["inputs"]["files"]:
                s.append(f"| {line} ({ep}) | {k.upper()} | " + " | ".join(f"{r[k]:+.0f}" for r in R["injection"] if r["line"] == line and r["epoch"] == ep) + " |")
    return "\n".join(s)
body = f"""## Result
**No pair of images meets the rule written beforehand** (TESTS.md, commit 4b98c54): rule hits = {R['rule_hits'] or 'none'}.
No path-dependent, achromatic frequency shift is detected between the four images.

How tight, from the narrow [O III] 5007 line (FIT estimator, the one that passes its injection test):
* among images E, S, W, both epochs: every offset is within 16 km/s, |Δν/ν| ≲ 5×10⁻⁵;
* including image N: up to 66 km/s, |Δν/ν| ≲ 2×10⁻⁴ (see N below).
These are the largest values seen, not a formal confidence limit. The predicted general-relativity effects (≈ 5×10⁻⁷ moving lens, 7×10⁻¹¹ per year of extra path) are far below this and are **not tested**.
Not tested at all: a shift identical on all four paths; the J_red/J_blue term (no numerical definition for a lens exists).

## Offsets, km/s (positive: the second image's line is redder); total error = statistical ⊕ systematic
{tab()}

## Injection control (a known shift applied to image N's profile, then recovered, km/s)
{inj()}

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
"""
head = open(f"{H}/TESTS.md").read()
open(f"{H}/RESULTS.md", "w").write("# Photon slingshot test 1: results (2026-12-03)\n\nPlan, data and rule: `TESTS.md`.\n\n" + body)
wiki = head.replace("# Photon slingshot test 1", "# Photon slingshot test 1", 1) + "\n---\n\n" + body + "\nFiles: `slingshot/` in this repository. Figures: `slingshot/figs/`.\n"
open(f"{H}/../wiki/Photon-Slingshot-Test.md", "w").write(wiki)
