# Sgr A* (dust target D5): JWST level-3 IFU cubes, download of 2026-11-28 (Yoga, primary machine)

The "later, separate list" named in `make_manifest.py`: public JWST level-3 IFU products within 120″ of Sgr A*
(266.41684°, −29.00781°): **S3D cubes + X1D extracted spectra** of MIRI/NIRSpec IFU programs 1266, 2075, 2491, 3166,
6095 and 1939's NIRSpec IFU. Purpose: PAH and dust features, H₂, for the dust (not black-hole) interest at the Galactic Center.

| program | files | GB |
|---|---|---|
| 1266 | 128 | 2.17 |
| 1939 | 4 | 2.26 |
| 2075 | 184 | 2.99 |
| 2491 | 184 | 4.08 |
| 3166 | 96 | 3.21 |
| 6095 | 2 | 0.18 |
| **total** | **598** | **14.88** |

- Manifest: `make_manifest_ifu.py` → `manifest_ifu.json` (copied from `make_manifest.py`, selection changed only). The
  region query of the original did not return in 15 min at the Galactic Center; the copy asks MAST for the six programs
  (`query_criteria`) and applies the same 120″ cut locally (comment in the script).
- Destination: `/media/rendier/Telescope Data/BulletCluster/Dust/Sagittarius_A_star/JWST/<program>/`, beside the 118 imaging files.
- Run: systemd user unit **`tdl-sgra_ifu`** (MemoryMax 3G, idle I/O) running `Yoga-telescope-download/run_download.sh` with
  `--require-mount "/media/rendier/Telescope Data"` and `--trust-server-size`; state `state_ifu.json` (sha256 per file),
  log `download_ifu.log`. `[size-fix]` lines = MAST's listed size differs from the served size; the served size is used.
- Status: `systemctl --user status tdl-sgra_ifu`; stop (state saved, resumes): `systemctl --user stop tdl-sgra_ifu`.
