# Changelog

Generated from the git history of BulletCluster by `tools/joss_check.py --scaffold` on 2026-12-17; every entry is a commit's date and first line. There are no tagged releases yet: everything below is unreleased.


## 2026-12

- 2026-12-15 standard ACA page regenerated (ACA-021)
- 2026-12-15 ACA-021: the Fermat-Monster 'N-shape theorem' engine retracted: banner above unchanged text, pointer to the autopsy in ValaQuenta/archive/ACA-021_fermat_monster
- 2026-12-05 Reference literature is always ignored; only source notes are tracked (files kept on disk)
- 2026-12-05 References: mirror the sources used here (downloads stay local; notes committed)
- 2026-12-03 slingshot test 1: HE 0435 four-image line comparison; no path-dependent shift by the pre-written rule
- 2026-12-03 slingshot: test 1 written down before measurement (HE 0435-1223 NIRSpec IFU)
- 2026-12-02 Sgr A*: 14B-154 request, IFU download notes and manifest builder; requirements.txt
- 2026-12-02 scaffold viewers: the navigation contract (scaffold gallery, repository page, all galleries)
- 2026-12-01 Merge branch 'main' of https://github.com/michaelrendier/BulletCluster
- 2026-12-01 Note the NRAO warning on BY143 (2018-09-21 block: some scheduled scans may have been skipped) in the paper draft and the request list

## 2026-11

- 2026-11-30 Scaffold gallery in the standard gallery style: standard tokens, header with back links, theme toggle
- 2026-11-30 Follow the ValaQuenta restructure: engines/<category>/<engine>, working/engines_pending (tools/propagate_layout.py); 4 files
- 2026-11-28 ACA-001: the retracted 'Yang-Mills mass gap / BAO spectral residue' wording replaced (originals in ContextPlease/INFRACTIONS.md), retraction banners, standard w
- 2026-11-28 gitignore: Yoga bundle links, job state and logs
- 2026-11-27 nrao_fetch: new requests by project name and size, --only; Yoga primer updated
- 2026-11-27 Yoga bundle: CLAUDE.md primer, job runner, Euclid DR1 and MAST manifest builders, DES J0408-5354 jobs; Galactic Center NRAO request list
- 2026-11-27 Einstein-cross survey (JWST, polarization, Euclid DR1), Sgr A* full-polarization project list, manifest size corrections
- 2026-11-27 Sgr A* as dust target D5 (survey, JWST imaging manifest); NRAO EVLA links return 404; crab_fetch tool for the second machine
- 2026-11-26 INSTALL.md and requirements.txt (own .venv; system-software block)
- 2026-11-21 Scaffold gallery, overlay report and viewers: contact header and footer (email, Facebook, ORCID)
- 2026-11-20 Scaffold gallery launcher over local http so Firefox shows the favicon (it stores none for file:// pages)
- 2026-11-20 Primer: telescope data ledger (keep / candidate), what each evaluation used, honest state, downloads recorded, return path to Equation Space
- 2026-11-20 Scaffold gallery, report and viewers: use the author's favicon (neorendier 50px) as an embedded icon; favicon.png/.ico added
- 2026-11-20 NRAO record: the 920.9 GB request is the author's 11B-341, not the Crab project 14B-341 (to be requested by the author)
- 2026-11-20 NRAO requests: record the author's sizes, match requests to projects (inferred from request order, 11A-268 anchored), total still to download 2,618.0 GB
- 2026-11-20 Record the NRAO Crab download requests and methods (nothing downloaded): README without keys; keyed links kept in a gitignored private file
- 2026-11-20 Gallery: zoomable SVG field viewers (Pillars shear, Crab polarization) as items at the top of their target's group; viewers carry gallery-target metadata so new
- 2026-11-20 Zoomable SVG viewers (vector field + field lines, harpoon style): Pillars shear, Crab polarization; Pillars shear follow-up in TODO (global x-axis-aligned orien
- 2026-11-20 Shear and real-polarization overlays for the scaffolds: shear measured from JWST NIRCam (Bullet validated against the Lenstool model, z=5.6), Crab HST polarizat
- 2026-11-20 scaffolds/overlays: Crab HST polarization reduction (ACS + NICMOS cross-check) and a tile-wise JWST shear measurement script (in progress)
- 2026-11-20 Verified telescope data inventory 2026-11-20: every FITS opened (5,830 of 5,835), by-target table, Bullet lens-model zip now on disk
- 2026-11-17 scaffolds: Crab NIRCam composite; Witch's Hat environment requirements and CASA fix script
- 2026-11-17 Add .nojekyll so GitHub Pages serves the files as they are (no Jekyll build)
- 2026-11-17 scaffolds: interactive raw|false-colour gallery with every JWST scaffold image (nine non-Bullet targets)
- 2026-11-17 Crab: download 2 record and drive fault
- 2026-11-17 Crab VLA/GBT request v2: pulsar polarization over time
- 2026-11-17 Crab retrieval complete: 43/43 verified
- 2026-11-16 Crab Nebula retrieval record, manifest, VLA request
- 2026-11-16 Add NOTEBOOK_CATALOG.ipynb: every notebook with kernel and synopsis
- 2026-11-14 RECIPE: XMM fetch complete; archives tested with tar -tf (corrects the wording of 109416b)
- 2026-11-14 already_evaluated: XMM Q2237+0305 fetched (3 observations, 2.4 GB, archives test ok)
- 2026-11-14 already_evaluated: Q2237+0305 re-fetch onto Telescope Data (HST 66.98 GB verified, Chandra), drive-fall incident, XMM started
- 2026-11-04 README: Still Needed and Data Sources now match the verified inventory
- 2026-11-04 Verified data inventory; one data root (bc_paths.py); README/catalog made consistent

## 2026-10

- 2026-10-25 NOTICE: NRAO/GBO data acknowledgement; catalog and README pointers
- 2026-10-25 Dust: catalog of targets (zodiacal light, Pillars of Creation, DART) with measured MAST sizes
- 2026-10-22 HE 0435-1223: HST + JWST + ALMA downloaded (5.8 GB); ALMA script uses public DataLink; run states and logs
- 2026-10-22 HE 0435-1223: download catalog + per-telescope scripts (JWST first), NRAO/ALMA holdings
- 2026-10-20 lens_delay.py (GR time-delay toolset) + manual, slingshot primer, candidate-page images, validation state; ignore Refsdal papers
- 2026-10-19 Next Einstein-cross candidate survey: four-camera JWST check, multi-wavelength tally, candidates page
- 2026-10-19 NRAO holdings for Q2237+0305: 21 execution blocks, sizes, download route
- 2026-10-19 Chandra Q2237 fetch: script, manifests, recipe (40 obsids, 280 files)
- 2026-10-19 pending: Euclid DR1 check for Q2237+0305
- 2026-10-19 already_evaluated: Q2237+0305 all-band accounting (metadata survey)
- 2026-10-19 already_evaluated: retrieval records for Huchra's Lens and the Bullet Cluster scaffold
- 2026-10-19 huchra mode: --huchra-target, --only, wrapper SUBDIR/EXTRA_ARGS
- 2026-10-18 Huchra's Lens: restart/backoff wrapper for the JWST and polarization stages; both stages recorded EMPTY for Q2237+0305
- 2026-10-18 huchras_lens output dir + downloader --huchra mode (Q2237+0305 experiment)
- 2026-10-14 README: licence statement now GNU GPL v3.0
- 2026-10-14 Add standard GNU GPL v3.0 LICENSE

## 2026-09

- 2026-09-02 seed paper_draft.md with the "gravity is a shape, not a stuff" abstract

## 2026-08

- 2026-08-28 Migrate CLAUDE_PRIMER to ContextPlease/hist_prime; commit pending optical/radio file cleanup (deletions + validation manifest)
- 2026-08-17 Cleanup/: separate actual results from methodology tests; retract the rest
- 2026-08-16 channel closure: scope note on cage/guest, and the reversibility result
- 2026-08-15 Einstein-cross validation download resumed; L_IO spec; .part ignored

## 2026-07

- 2026-07-31 Trim regeneratable heavy artifacts before push: drop background_cache.npz, pixel_field renders, profile/radial .npz and l_io .npy arrays (all reproduced from so
- 2026-07-31 lensing validation: Planck polarization foreground + JWST dust-confound test; ignore .fits/.pid/download-state artifacts
- 2026-07-17 Add real JWST+Chandra background composite and DM/L_IO/polarization synthesis
- 2026-07-12 Run L_(I|O) GR photon-path engine on real shear; add giant native-res polarization/ptychography maps
- 2026-07-11 Add native-pixel-resolution shear vector field
- 2026-07-11 Add Chandra X-ray preview images (contour-overlay JPGs, multiple ObsIDs)
- 2026-07-11 Add JWST prep pipeline: field-line/EB decomposition, radial profiles, download state
- 2026-07-11 Add Abrikosov Vortex Test and Bullet Cluster social banner images

## 2026-06

- 2026-06-29 Add Abrikosov Vortex Test social banner and display at top of README
- 2026-06-29 fix: JWST download script — use astroquery.mast, correct MAST API endpoint
- 2026-06-29 BulletCluster: Abrikosov vortex lattice dark matter experiment
- 2026-06-29 Initial commit
