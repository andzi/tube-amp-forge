# G1 ECC88 Curve-Digitization and Koren-Validation Protocol

**Created:** 2026-11-30T10:06:43+02:00  
**Revision:** 0.1  
**Status:** Validation procedure and fitting utility prepared; curve digitization NOT performed  
**Gate:** G1 OPEN  
**Requirements:** OUT-002, OUT-006, OUT-009, PERF-005, PERF-007  
**Primary source:** JJ Electronic, E88CC datasheet, 2 pages, official PDF linked below  
**Fitting utility:** `analysis/xlr/fit_e88cc_koren_from_digitized_curves.py`

## 1. Objective

Replace the single-typical-point check with a traceable multi-point comparison of the third-party JJ-E88CC Koren model against JJ's published typical characteristic curves.

The datasheet contains:
- Plate characteristics (I_a=f(U_a)), grid curves labelled −1 V through −6 V.
- Transfer characteristics (I_a=f(-U_{g1})) at (U_a=60\;V), (90\;V) and (120\;V).
- A published typical point at (U_a=90\;V), (U_g=-1.3\;V), (I_a=15\;mA), (g_m=12.5\;mA/V), (r_i=2.6\;k\Omega), (mu=33).

Official source: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf, page 1 for typical data and page 2 for characteristic graphs.

## 2. Evidence limitation encountered

The official PDF was opened and its graph page visually inspected. The available browser rendering supplied a raster screenshot, but the original PDF bytes/vector graph could not be retrieved into the calculation runtime during this pass. A direct download attempt failed because the runtime could not resolve the host.

**Therefore no curve coordinates have been entered, no curve has been declared digitized, and no fit has been run.** Estimating coordinates by eye from the displayed screenshot would create false precision and would not provide a reproducible pixel-to-axis calibration record.

This is an evidence/access limitation, not evidence that the Koren model passes or fails multi-point validation.

## 3. Digitization protocol

When the source PDF is available locally:

1. Preserve the unmodified PDF and record its SHA-256 checksum, retrieval date and source URL.
2. Extract the characteristic-graph page at native or high resolution without resampling the axes independently.
3. Calibrate each graph using at least two labelled ticks per axis; record pixel coordinates and corresponding engineering values.
4. Digitize each labelled curve independently. Record curve family, curve ID, (V_{pk}), (V_{gk}), (I_a), and estimated current-reading uncertainty.
5. Avoid points where curves overlap, are obscured by labels, or are clipped at graph boundaries.
6. Reserve entire curves or voltage regions for independent validation. Do not randomly split adjacent points from the same trace and call them independent.
7. Include both plate and transfer families in the fitting set. Keep the published typical point as an independent cross-check rather than forcing it into the fit.
8. Preserve the digitizer project/export, source image, calibration notes and CSV alongside the fitted model.

Suggested digitization uncertainty is to be calculated from actual line thickness, pixel resolution and grid spacing; do not assume a universal ±mA figure.

## 4. Fitting and validation method

The script fits the six Koren parameters (mu), (ex), (KG1), (KP), (KVB), and (VCT) by weighted nonlinear least squares. The weight for each point is its declared digitization uncertainty.

CSV schema:

`curve_family,curve_id,vpk_v,vgk_v,ia_ma,split,uncertainty_ma`

- `curve_family`: `plate` or `transfer`
- `curve_id`: e.g. `plate_vg_minus1` or `transfer_va90`
- `split`: `train` or `validation`
- `uncertainty_ma`: point-specific uncertainty derived from graph resolution

The script requires at least 12 training points, four independent validation points, three training curve IDs and both curve families. It reports bias, MAE, RMSE and maximum absolute residual for original and fitted models, separately for training and validation and by curve family. It flags fitted parameters at imposed search bounds.

Run:

```bash
python analysis/xlr/fit_e88cc_koren_from_digitized_curves.py path/to/e88cc_digitized_points.csv
```

Dependency: Python 3 and NumPy/SciPy.

The bounds in the fitting utility are numerical search bounds only; they are not manufacturer limits or validated parameter ranges. A fit must not be accepted solely because its training residual is low. Review independent validation, curve-wise residual shape, parameter identifiability and sensitivity to digitization uncertainty.

## 5. Relevance to the proposed XLR operating regions

The preceding unapproved candidate calculation placed the differential-pair sections near (V_{pk}=96.9\;V), (V_{gk}=-1.97\;V), and the follower sections near (V_{pk}=79.8\;V), (V_{gk}=-1.30\;V). These are near the datasheet's plotted (V_a=90\;V) transfer curve and the −1/−2 V plate curves, making accurate extraction in that region particularly important.

The published typical point at 90 V and −1.3 V is useful but does not independently establish curvature or incremental parameters over the complete operating region.

## 6. Acceptance criteria — proposed analysis checks, not project requirements

Before calling the model sufficiently characterized for further analytical screening:
- Both plate and transfer validation sets must be represented.
- No systematic residual trend with voltage or grid bias should remain unexplained.
- Report validation bias, MAE, RMSE and maximum residual in mA and as a percentage of the observed current where meaningful.
- Recalculate local (g_m), (r_p) and (mu) numerically at the candidate operating regions and compare against slopes implied by digitized curves.
- Test sensitivity to graph-reading uncertainty and alternative training/validation curve assignments.
- Keep capacitance, noise, microphonics, heater effects, ageing and production spread outside the claimed scope unless separately sourced/modelled.

No universal numeric residual threshold is invented here. A threshold must be related to the intended calculation (DC bias, headroom, THD or mismatch) and reviewed before use.

## 7. Engineering and safety status

This work does not select or approve the active XLR topology, tube operating point, tail source, auxiliary rails or 180 V B+ assumption. No hardware construction or energized testing is authorized by this analysis. Mains/B+ work remains restricted to competent personnel using appropriately rated equipment, safe discharge and voltage verification; protective earth remains bonded.

## 8. Verification record

**Performed:** official datasheet opened; typical-point data and graph labels confirmed; validation procedure and fitting utility committed.

**Not performed:** raw-PDF acquisition into the calculation runtime, curve digitization, model fitting, independent validation, script execution, LTspice/SPICE simulation, Monte Carlo, physical measurement or G1 closure.

G1 remains OPEN.


## Fitting-utility independence safeguard — 2026-11-30T17:29:00+02:00

- [x] Updated `analysis/xlr/fit_e88cc_koren_from_digitized_curves.py` to require training and validation curve IDs to be disjoint, preventing points from the same traced curve appearing in both sets.
- [x] Required both plate and transfer families in each split; added rejection of empty curve IDs and non-finite numeric inputs.
- [x] Re-fetched the committed utility and statically checked that all safeguards are present.
- [x] Syntax-compiled and exercised a local mirror of the validation logic with synthetic split fixtures: valid disjoint split accepted; overlapping curve IDs and missing validation family rejected. This tests the validation logic only, not the curve-fitting model or the committed script from a clean checkout.
- [ ] Execute the exact committed utility from a clean checkout with a controlled test fixture, then with calibrated JJ curve data.
- [ ] No curve digitization, model fitting, independent model validation, SPICE simulation, physical measurement or G1 closure occurred.
