#!/usr/bin/env python3
"""Manifest of the public JWST level-3 IFU products (S3D cubes + X1D extracted spectra) within 120 arcsec of Sgr A*, for the dust
target D5: the "later, separate list" of make_manifest.py (MIRI/NIRSpec IFU programs 1266, 2075, 2491, 3166, 6095, plus 1939's NIRSpec IFU).
Copied from make_manifest.py on 2026-11-28 (Yoga) and changed only in the selection. Run in BulletCluster/.venv; read-only
against MAST; writes manifest_ifu.json beside this file. Cubes land in the same JWST/<program>/ folders as the imaging."""
import json, os, urllib.parse, astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.mast import Observations
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/media/rendier/Telescope Data/BulletCluster/Dust/Sagittarius_A_star/JWST"
Observations._session.headers["User-Agent"] = "Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0"
PROGS = {"1266", "2075", "2491", "3166", "6095", "1939"}
c = SkyCoord(266.41684 * u.deg, -29.00781 * u.deg)
# query_region(c, 120") at the Galactic Center did not return in 15 min on 2026-11-28 (every mission's observations of the most
# crowded field in the sky). Same selection, faster: ask MAST for these programs only, then apply the 120" cut here.
o = Observations.query_criteria(obs_collection="JWST", proposal_id=sorted(PROGS), calib_level=3, dataRights="PUBLIC")
sep = SkyCoord(o["s_ra"] * u.deg, o["s_dec"] * u.deg).separation(c)
j = o[sep < 120 * u.arcsec]
print("JWST level-3 public obs of these programs:", len(o), "| within 120 arcsec:", len(j))
rows = [r for r in j if str(r["proposal_id"]) in PROGS and "IFU" in str(r["instrument_name"]).upper()]
print("IFU level-3 public obs:", len(rows))
seen, items = set(), []
ids = [str(r["obsid"]) for r in rows]
prog_of = {str(r["obsid"]): str(r["proposal_id"]) for r in rows}
for i in range(0, len(ids), 15):
    for attempt in range(4):
        try:
            pl = Observations.get_product_list(ids[i:i + 15]); break
        except Exception as e:
            print("retry", e)
    else:
        continue
    for p in pl:
        if str(p["calib_level"]) != "3" or str(p["productSubGroupDescription"]) not in ("S3D", "X1D"):
            continue
        fn = str(p["productFilename"])
        if fn in seen:
            continue
        seen.add(fn)
        pid = prog_of.get(str(p["parent_obsid"]), "unknown")
        items.append({"url": "https://mast.stsci.edu/api/v0.1/Download/file?uri=" + urllib.parse.quote(str(p["dataURI"]), safe=""),
                      "dest": f"{ROOT}/{pid}/{fn}", "size": int(p["size"])})
items.sort(key=lambda x: (x["dest"].split("/")[-2], x["size"]))
json.dump(items, open(os.path.join(HERE, "manifest_ifu.json"), "w"), indent=1)
tot = sum(x["size"] for x in items)
print(len(items), "files,", round(tot / 1e9, 2), "GB")
by = {}
for x in items:
    by.setdefault(x["dest"].split("/")[-2], [0, 0]); by[x["dest"].split("/")[-2]][0] += 1; by[x["dest"].split("/")[-2]][1] += x["size"]
for k, v in sorted(by.items()):
    print(" ", k, v[0], "files", round(v[1] / 1e9, 2), "GB")
