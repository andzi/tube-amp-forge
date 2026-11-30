# G2 — JJ E88CC Koren Model Typical-Point Mismatch

**Revision:** 0.1  
**Recorded:** 2026-11-30T23:10:12+02:00 (Europe/Vilnius)  
**Status:** Analytical model check; curve validation incomplete  
**Gate:** G2 PHONO MM/MC — OPEN

## 1. Objective

Quantify the known mismatch between the curated third-party JJ-E88CC Koren model and the typical operating point published in the JJ E88CC datasheet. The result qualifies the uncertainty attached to the candidate MM operating points, gm-based noise calculations and nonlinear headroom screens.

## 2. Source and method

Primary source: JJ Electronic, *E88CC R.F. double triode* datasheet, two pages. Page 1 gives the typical point:
- \(U_a=90\ \mathrm{V}\)
- \(U_g=-1.3\ \mathrm{V}\)
- \(I_a=15\ \mathrm{mA}\)
- \(g_m=12.5\ \mathrm{mA/V}\)
- \(r_i=2.6\ \mathrm{k\Omega}\)
- \(\mu=33\)

The comparison evaluates the repository's exact JJ-E88CC Koren parameters using the same current equation and central finite-difference derivatives used by the existing model-validation utility. At this common-cathode datasheet point, \(V_{pk}=U_a\) and \(V_{gk}=U_g\).

This is a one-point analytical model check, not curve digitization, fitting, SPICE or measurement.

## 3. Calculated comparison

| Quantity | JJ typical datasheet | Koren model | Model error |
|---|---:|---:|---:|
| Anode current \(I_a\) | 15.000 mA | 13.226 mA | −11.83% |
| Transconductance \(g_m\) | 12.500 mS | 11.443 mS | −8.46% |
| Anode resistance \(r_i\) | 2.600 kΩ | 3.067 kΩ | +17.97% |
| Amplification factor \(\mu\) | 33.00 | 35.097 | +6.36% |

Absolute differences:
- \(I_a\): −1.774 mA.
- \(g_m\): −1.057 mS.
- \(r_i\): +0.467 kΩ.
- \(\mu\): +2.097.

The model is not sufficiently accurate at this point to treat its E88CC current and incremental parameters as exact manufacturer behavior.

For comparison, the same method gives the curated JJ-ECC83S model at its published typical point (250 V, −2 V): current +5.10%, gm +3.77%, rp −7.44% and μ −3.95%. This does not validate ECC83S curves either; it only shows the E88CC mismatch is materially larger at the respective published typical points.

## 4. Consequences for the G2 candidate

The current MM candidate uses Koren-derived E88CC operating points:
- Input gain triode: approximately 1.631 mA, \(g_m=4.378\ \mathrm{mS}\).
- RIAA cathode follower: approximately 12.007 mA, \(g_m=11.143\ \mathrm{mS}\).

The datasheet typical point is not at either candidate operating point. The one-point discrepancy does not provide a valid correction factor for the candidate Q-points. It does mean that:
- candidate E88CC current, gm, rp, gain and output-resistance estimates have material model uncertainty;
- the Blencowe noise estimate, which depends on gm and Ia, inherits that uncertainty;
- nonlinear THD, overload and plate-dissipation predictions using the model must remain screening estimates;
- a single-point normalization or global scale factor must not be used as a substitute for curve validation.

The existing Blencowe constants are themselves historical average-valve parameters, so combining them with uncertain Koren-derived gm values compounds uncertainty rather than producing a JJ-specific prediction.

## 5. Curve-validation status

The official JJ datasheet's second page contains transfer curves at 60 V, 90 V and 120 V and plate curves labelled from 0 V to −6 V grid bias. The PDF has been opened and the curve labels inspected. However, the original PDF graph page has not been acquired into the calculation runtime as a calibrated image; no point coordinates, pixel-axis calibration, uncertainty budget or independent validation set have been generated.

No digitization or curve fit is claimed. Visual estimation from a displayed graph is not substituted for calibrated extraction.

The next valid model-validation step is to preserve the original PDF, calibrate the graph axes, digitize multiple plate and transfer curves with point-specific uncertainty, and compare the unmodified model against independent curves before considering a fit. The existing protocol in docs/G1_E88CC_CURVE_DIGITIZATION_AND_KOREN_VALIDATION_PROTOCOL_REV0_1.md defines the process.

## 6. Engineering disposition

**Classification:** manufacturer typical specification / analytical calculation / model limitation.  
**Status:** no model approval; no operating point or circuit value approved.

Continue using the Koren E88CC model only for explicitly labelled preliminary screening. Do not claim model validation or use it as sole evidence for final G2 headroom, THD, noise or dissipation conclusions.

No SPICE simulation, physical measurement, curve digitization, model fitting, safety review or G2 gate closure was performed.

## 7. Source

JJ Electronic, *E88CC R.F. double triode*, manufacturer PDF:  
https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf

The source PDF itself remains subject to repository archival; the transcription is in docs/datasheets/JJ_E88CC_6922_DATASHEET_TRANSCRIPTION.md.
