#!/usr/bin/env python3
"""Photon slingshot test 1 (see TESTS.md): line positions of the four images of HE 0435-1223 compared, two epochs.  Reads the cubes; writes out/ and figs/."""
import json, os
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import maximum_filter
from scipy.optimize import curve_fit
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = "/media/rendier/Telescope Data/BulletCluster/EinsteinCrosses/HE_0435-1223/JWST/"
EPOCHS = {"2022-10-13": "nirspec_o008_s3d.fits", "2023-01-01": "nirspec_o012_s3d.fits"}
Z = 1.69                                                            # ASSIGNED: places the windows only
C = 299792.458
LINES = {"Hbeta": (4862.7, 4800, 4930), "OIII5007": (5008.24, 4985, 5035), "Halpha": (6564.6, 6450, 6690)}   # rest A: line, window
RNG = np.random.default_rng(1198)

def load(fn):
    h = fits.open(DATA + fn, memmap=True)
    hd = h["SCI"].header
    cube = np.array(h["SCI"].data, float); err = np.array(h["ERR"].data, float)
    wav = (hd["CRVAL3"] + (np.arange(cube.shape[0]) + 1 - hd["CRPIX3"]) * hd["CDELT3"]) * 1e4      # observed, Angstrom
    return cube, err, wav, WCS(hd).celestial

def spots(cube, wcs):
    img = np.nan_to_num(np.nanmedian(cube, axis=0))
    inner = np.isfinite(cube).mean(axis=0) > 0.9
    pk = (img == maximum_filter(img, 7)) & inner
    ys, xs = np.nonzero(pk); order = np.argsort(img[ys, xs])[::-1][:5]
    P = []
    for y, x in zip(ys[order], xs[order]):                          # flux-weighted centroid in a 5x5 box
        yy, xx = np.mgrid[y-2:y+3, x-2:x+3]; w = np.clip(img[yy, xx] - np.median(img[yy, xx]), 0, None)
        P.append((float((xx*w).sum()/w.sum()), float((yy*w).sum()/w.sum())))
    P = np.array(P); lens = int(np.argmin(((P - P.mean(0))**2).sum(1)))
    sky = wcs.pixel_to_world(P[:, 0], P[:, 1])
    out = {"lens": tuple(P[lens])}
    others = [i for i in range(5) if i != lens]
    off = {i: (((sky[i].ra - sky[lens].ra).deg * np.cos(sky[lens].dec.rad)) * 3600, (sky[i].dec - sky[lens].dec).deg * 3600) for i in others}   # east, north
    names = {"N": max(others, key=lambda i: off[i][1]), "S": min(others, key=lambda i: off[i][1]), "E": max(others, key=lambda i: off[i][0]), "W": min(others, key=lambda i: off[i][0])}
    if len(set(names.values())) != 4:
        raise SystemExit(f"image naming is ambiguous: {names} {off}")
    for n, i in names.items(): out[n] = tuple(P[i]); out[n + "_offset_arcsec_EN"] = off[i]
    return out, img

def masks(shape, pos, r, ann=(4, 6)):
    yy, xx = np.mgrid[:shape[0], :shape[1]]; d = np.hypot(xx - pos[0], yy - pos[1])
    return d <= r, (d >= ann[0]) & (d <= ann[1])

def spectrum(cube, err, pos, r=2.0):
    ap, an = masks(cube.shape[1:], pos, r)
    bg = np.nanmedian(cube[:, an], axis=1)
    f = np.nansum(cube[:, ap] - bg[:, None], axis=1); e = np.sqrt(np.nansum(err[:, ap] ** 2, axis=1))
    bad = np.isfinite(cube[:, ap]).sum(1) < ap.sum()
    f[bad] = np.nan
    return f, e

def window(wav, f, line, scale=1.0):
    l0, a, b = LINES[line]; mid, half = (a + b) / 2, (b - a) / 2 * scale
    m = (wav >= (mid - half) * (1 + Z)) & (wav <= (mid + half) * (1 + Z))
    w, y = wav[m], f[m]
    ok = np.isfinite(y); y = np.interp(w, w[ok], y[ok])
    k = max(4, len(w) // 8); edge = np.r_[0:k, len(w)-k:len(w)]
    y = y - np.polyval(np.polyfit(w[edge], y[edge], 1), w)
    return w, y

def xc(w, ya, yb):
    """velocity of b relative to a (km/s), positive = b redder."""
    lw = np.log(w); g = np.linspace(lw[0], lw[-1], len(w) * 20); d = g[1] - g[0]
    a = np.interp(g, lw, ya); b = np.interp(g, lw, yb); a = (a - a.mean()) / a.std(); b = (b - b.mean()) / b.std()
    L = len(g) // 4
    lags = np.arange(-L, L + 1)
    c = np.array([np.dot(a[L:-L], b[L + k:len(b) - L + k]) for k in lags])
    i = int(np.argmax(c))
    if i in (0, len(c) - 1): return np.nan
    p = 0.5 * (c[i-1] - c[i+1]) / (c[i-1] - 2*c[i] + c[i+1])
    return (lags[i] + p) * d * C

def gauss(w, A, mu, s, c0, c1): return A * np.exp(-0.5 * ((w - mu) / s) ** 2) + c0 + c1 * (w - mu)

def centre(w, y, line):
    l0 = LINES[line][0] * (1 + Z)
    half = {"Hbeta": 70, "OIII5007": 22, "Halpha": 90}[line] * (1 + Z)
    near = np.abs(w - l0) < half
    pk = w[near][np.argmax(y[near])]
    m = np.abs(w - pk) < {"Hbeta": 35, "OIII5007": 12, "Halpha": 45}[line] * (1 + Z)
    try:
        p, _ = curve_fit(gauss, w[m], y[m], p0=[y[m].max(), pk, 8 * (1 + Z), 0, 0], maxfev=4000)
    except Exception:
        return np.nan, np.nan, np.nan
    if not (w[m][0] < p[1] < w[m][-1]) or p[0] <= 0: return np.nan, np.nan, np.nan
    return p[1], abs(p[2]), p[0]

def offsets(wav, sa, sb, line, scale=1.0):
    w, a = window(wav, sa, line, scale); _, b = window(wav, sb, line, scale)
    ca, cb = centre(w, a, line)[0], centre(w, b, line)[0]
    return xc(w, a, b), (cb - ca) / ca * C

