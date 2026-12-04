#!/usr/bin/env python3
"""Trace the oddities of the first run (added AFTER seeing the results; does not change the pre-written rule)."""
import numpy as np, warnings; warnings.filterwarnings("ignore")
import he0435_slingshot_core as S
for ep, fn in S.EPOCHS.items():
    cube, err, wav, wcs = S.load(fn); pos, img = S.spots(cube, wcs)
    print("==", ep)
    for n in "NESW":
        x, y = pos[n]; ap, an = S.masks(cube.shape[1:], pos[n], 2.0)
        lost = []
        for line in S.LINES:
            _, a, b = S.LINES[line]; m = (wav >= a*(1+S.Z)) & (wav <= b*(1+S.Z))
            f, _e = S.spectrum(cube, err, pos[n], 2.0); lost.append(f"{line} {np.isnan(f[m]).sum()}/{m.sum()}")
        w, yy = S.window(wav, S.spectrum(cube, err, pos[n], 2.0)[0], "OIII5007"); mu, s, A = S.centre(w, yy, "OIII5007")
        print(f"  {n} pixel ({x:.1f},{y:.1f}) planes lost to bad spaxels: {', '.join(lost)} | [OIII] fit sigma {s/mu*S.C:.0f} km/s")
    sp = {n: {r: S.spectrum(cube, err, pos[n], r)[0] for r in (1.5, 2.0, 2.5, 3.0)} for n in "NESW"}
    print("  [OIII] FIT E->W / N->E by (radius, window scale):")
    for r in (1.5, 2.0, 2.5, 3.0):
        print(f"    r={r}: " + "  ".join(f"x{sc}: {S.offsets(wav, sp['E'][r], sp['W'][r], 'OIII5007', sc)[1]:+7.1f} / {S.offsets(wav, sp['N'][r], sp['E'][r], 'OIII5007', sc)[1]:+7.1f}" for sc in (0.8, 1.0, 1.2)))
