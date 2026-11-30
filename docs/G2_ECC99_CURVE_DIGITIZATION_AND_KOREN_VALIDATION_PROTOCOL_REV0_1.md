# G2 ECC99 Curve-Digitization and Koren-Validation Protocol

**Revision:** 0.1  
**Recorded:** 2026-11-30T23:59:45+02:00 (Europe/Vilnius)  
**Status:** Procedure prepared; source curves NOT digitized; model validation OPEN  
**Gate:** G2 PHONO / G5 auxiliary power  
**Primary source:** JJ Electronic, ECC99 official two-page datasheet  
**Fitting utility:** analysis/phono/fit_ecc99_koren_from_digitized_curves.py

## 1. Objective

Validate the third-party JJ-ECC99 Koren model around the proposed phono final-follower operating region. The exploratory point is approximately Vpk=163 V and Vgk=−7 V. The current model predicts 2.374 mA, gm=2.720 mS and rp=7.295 kΩ per section, but the model has only been checked against the JJ typical point at 150 V / −4 V / 18 mA. That typical-point agreement does not validate the candidate region.

## 2. Manufacturer source and graph scope

Official source: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc99.pdf

The two-page datasheet provides:
- Typical point: Ua=150 V, Ug=−4 V, Ia=18 mA, gm=9.5 mA/V, ri=2.3 kΩ, μ=22.
- Transfer curves Ia=f(−Ug) at Ua=100 V, 150 V and 200 V.
- Plate curves Ia=f(Ua) for grid voltages −2 V through −20 V.
- Limiting values: Ua=400 V, Ik=60 mA, Uk/f=200 V and Wa=3.5 W per triode.
- Heater: 6.3 V / 0.8 A per tube.

The required validation region is Vpk approximately 150–200 V and Vgk approximately −6 to −14 V, with particular attention to −6, −8 and −10 V plate curves and the 150 V / 200 V transfer curves.

## 3. Source-access status

The official JJ PDF was opened through the web source and its graph page visually inspected. The browser supplied a rendered raster screenshot, but the raw PDF bytes could not be retrieved into the calculation runtime in this pass; a direct download attempt failed because the runtime could not resolve the host.

**No curve coordinates have been entered and no curve is claimed to be digitized.** Visual estimation from the screenshot is not an acceptable substitute for calibrated point extraction. The existing Koren candidate is therefore exploratory only.

## 4. Digitization protocol

When the original PDF is available in the calculation runtime:

1. Preserve the unmodified PDF and record its SHA-256 checksum, retrieval date, official URL and document page count.
2. Extract the curve page at native/high resolution without anisotropic resizing.
3. Preserve the extracted page image alongside the original PDF.
4. Calibrate each graph using at least two labelled ticks per axis; record pixel coordinates and corresponding voltage/current values.
5. Record the graph's linear axis mapping and the calibration residual at every labelled tick.
6. Digitize each labelled curve independently. Record curve family, curve ID, Ua/Vpk, Ug/Vgk, Ia and point-specific current uncertainty.
7. Extract plate curves around 140–220 V with special coverage around 160–170 V and grid curves −6, −8 and −10 V.
8. Extract transfer curves at Ua=150 V and 200 V around Ug=−6 to −14 V; retain 100 V curve for broader model discrimination.
9. Keep entire curve IDs or voltage regions reserved for validation. Never split adjacent points from one traced curve between training and validation.
10. Preserve the digitizer project/export, source image, calibration notes, CSV and any corrections. Never overwrite the original PDF or raw point export.

Uncertainty must be derived from actual line thickness, pixel resolution, grid spacing, curve overlap and axis-calibration residual. Do not assign a generic ±mA uncertainty without measuring the graph.

## 5. CSV schema and fitting

CSV columns:

curve_family,curve_id,vpk_v,vgk_v,ia_ma,split,uncertainty_ma

- curve_family: plate or transfer.
- curve_id: e.g. plate_vg_minus6, plate_vg_minus8, transfer_va150.
- split: train or validation.
- uncertainty_ma: point-specific digitization uncertainty.

The fitting utility uses weighted nonlinear least squares over the six Koren parameters. It requires:
- at least 12 training points and 4 validation points;
- at least 3 training curve IDs;
- both plate and transfer families in each split;
- disjoint training and validation curve IDs;
- finite numeric data and positive uncertainty.

Report training and validation bias, MAE, RMSE and maximum absolute residual, both overall and by curve family. Review residual shape, parameter-bound hits and sensitivity to the digitization uncertainty. A low training residual is not sufficient for acceptance.

Run:

python analysis/phono/fit_ecc99_koren_from_digitized_curves.py path/to/ecc99_digitized_points.csv

Dependencies: Python 3, NumPy and SciPy.

## 6. Candidate-region acceptance checks

Before relying on the fitted model for Q4:
- Validate Ia over the complete proposed Vpk/Vgk trajectory, not only the Q-point.
- Compare local gm and rp from the fitted model against slopes of the digitized manufacturer curves.
- Recalculate the dual-section parallel cathode follower with section mismatch and resistor tolerance.
- Check peak plate dissipation, cathode current, grid-to-cathode voltage and output swing.
- Check H2–H10 distortion and clipping recovery only after the model's static current curves are credible; grid current remains outside a conventional Koren triode model unless explicitly added.
- Do not infer ECC99 noise from the DC Koren model. Obtain suitable empirical data or measure representative tubes.

No universal numeric fit residual threshold is invented here. Any acceptance threshold must be related to the operating-point/headroom/distortion calculation and reviewed before the model is relied upon.

## 7. Engineering status

The ECC99 parallel follower remains an exploratory candidate. No tube, operating point, resistor, heater arrangement or auxiliary supply is approved. No curve digitization, model fitting, independent validation, SPICE simulation, physical measurement or safety review has been performed.
