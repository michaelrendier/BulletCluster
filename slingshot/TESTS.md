# Photon slingshot test 1: do the four images of HE 0435-1223 show the same line frequencies?

Written 2026-12-03, **before any line position was measured**. (Only the white-light images and headers had been looked at.)

## Question
Cody: a lensed photon may be accelerated past the mass and regain some of the frequency lost to cosmic expansion.

## Why this design
A separate unlensed comparison galaxy cannot work: a galaxy's distance is usually obtained from its redshift, and two galaxies at one distance differ in redshift by their own motions.
Four images of ONE quasar remove both: same source, same distance, same motion; only the paths differ. This tests for a **path-dependent** shift. A shift identical on all four paths would not show here.

## What is already established (script `../../ContextPlease/claude/scratchpad/2026-12-03_slingshot_moving_lens/`, 2026-10-20 tests)
Static lens: net shift exactly zero. Moving lens: ∓4MV/b (≈ 5×10⁻⁷ for cluster values), either sign. Longer path: slightly MORE redshift (7×10⁻¹¹ per year). All are far below what this data can resolve.

## Data (on disk; read only)
JWST NIRSpec IFU, program 1198, grating G140M / F100LP, target HE 0435-1223, 0.1″ spaxels, 0.97–1.89 µm, barycentric wavelengths, level-3 cubes:
| file | observed | effective exposure |
|---|---|---|
| `nirspec_o008_s3d.fits` | 2022-10-13 | 14005 s |
| `nirspec_o012_s3d.fits` | 2023-01-01 | 14005 s |

in `/media/rendier/Telescope Data/BulletCluster/EinsteinCrosses/HE_0435-1223/JWST/`.

## Inputs that are ASSIGNED (not measured here)
Source redshift 1.69 (from memory; used ONLY to place the search windows; the comparison between images does not depend on it). Rest wavelengths (vacuum, Å): Hβ 4862.7, [O III] 5008.24, Hα 6564.6.
Aperture radius 2 spaxels, sky/host annulus 4–6 spaxels; windows below. Variations of these give the systematic error.

## Method
1. In each cube find the five bright spots in the median image; the middle one is the lens galaxy; the other four are the images, named by direction from the lens (N, E, S, W).
2. Per image: aperture sum minus annulus median, plane by plane.
3. Per line window (rest Å: Hβ 4800–4930, [O III] 4985–5035, Hα 6450–6690): remove a straight continuum fitted to the window's edges.
4. Offset of image i against image j, two estimators: **XC** cross-correlation of the two continuum-removed profiles (sub-pixel by parabola at the peak); **FIT** Gaussian + line fit to each profile's peak, difference of centres.
5. Error: statistical from 300 noise draws of the cube's ERR (a lower limit: neighbouring spaxels are correlated); systematic = scatter over aperture radius 1.5/2/2.5/3 and window width ×0.8/1/1.2; total in quadrature.
6. Injection control: shift one real profile by a known Δv (±200, ±50, ±10 km/s) and recover it.

## What each outcome would mean (decided now)
* **Standard gravity:** every pairwise offset is consistent with zero within errors; any apparent offset differs between lines or between epochs.
* **Path-dependent slingshot (would count FOR):** for some pair, |Δv| > 5 × total error, with the same sign and a compatible value in at least TWO different lines, by BOTH estimators, in BOTH epochs. (A gravitational shift is achromatic.)
* **Counts AGAINST a large effect:** no pair meets that rule. The result is then an upper limit |Δν/ν| ≈ |Δv|/c at the achieved precision, and says nothing below it.

## Known ways to be fooled
Quasar variability across the time delays (broad lines most); differential magnification of an extended narrow-line region; microlensing (broad lines, continuum); NIRSpec cube resampling ripples in small apertures; wavelength calibration across the slicer; the [O III] line sits on the Hβ / Fe II wing.
