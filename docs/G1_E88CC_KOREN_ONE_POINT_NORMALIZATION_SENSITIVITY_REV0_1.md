# G1 Active ECC88 XLR — One-Point Koren Model Normalization Sensitivity

**Created:** 2026-11-30T10:02:00+02:00  
**Revision:** 0.1  
**Status:** Analytical model-sensitivity calculation; not a validated tube model  
**Gate:** G1 OPEN  
**Requirements:** OUT-002, OUT-006, OUT-009, PERF-005, PERF-007, PSU-001/002, SAFE-001–004  
**Parent:** `docs/G1_ACTIVE_ECC88_DIFFERENTIAL_PROPOSED_OPERATING_POINT_REV0_1.md`  
**Calculation:** `analysis/xlr/e88cc_koren_one_point_normalization.py`

## 1. Objective

Quantify how much the proposed active ECC88 XLR candidate's calculated DC operating points move if the third-party JJ-E88CC Koren model is normalized to the single published JJ typical-point anode current.

This is a sensitivity experiment only. A one-point current fit is not a curve fit, does not validate the model across voltage/current range, and must not be used to claim improved THD or CMRR accuracy.

## 2. Inputs and provenance

JJ Electronic's official E88CC datasheet gives the typical point:

- (V_a=90\;V)
- (V_{g}=-1.3\;V)
- (I_a=15\;mA)
- (g_m=12.5\;mA/V)
- (r_p=2.6\;k\Omega)
- \(\mu=33\)

Source: [JJ Electronic E88CC datasheet](https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf), page 1–2 (datasheet page numbering as PDF pages 1–2).

The unmodified third-party model is the JJ-E88CC Koren parameter set in the repository's curated model source:
`MU=35.56, EX=1.134, KG1=196.7, KP=278.19, KVB=300.0, VCT=0.0`.
Its provenance is recorded in `simulation/models/README.md`; the model is not a JJ-supplied validated nonlinear model.

Candidate stage assumptions are unchanged and unapproved:
- (B^+=180\;V)
- (R_a=10.0\;k\Omega) per differential-pair plate
- Ideal tail current (I_T=16.2272\;mA)
- (R_k=10.0\;k\Omega) per follower
- Both pair grids at 0 V DC; follower grid direct-coupled to the corresponding pair plate.

## 3. Method

The Koren current equation is evaluated at the JJ typical point. Since the Koren equation's current is inversely proportional to (KG1), a scalar normalization is:

[
KG1_{new}=KG1_{old}\frac{I_{model}}{I_{JJ}}
]

The original model predicts (13.2261\;mA) at the JJ typical point. Therefore:

[
KG1_{new}=196.7\frac{13.2261}{15.000}=173.4386
]

Only (KG1) is changed. All other Koren parameters remain unchanged. The pair and follower DC points are then independently re-solved using the same equations as the parent operating-point calculation.

## 4. Typical-point comparison

| Parameter | JJ published typical | Original Koren | KG1-normalized Koren |
|---|---:|---:|---:|
| Anode current | 15.000 mA | 13.226 mA (−11.83%) | 15.000 mA (fit) |
| Transconductance | 12.500 mA/V | 11.443 mA/V (−8.46%) | 12.978 mA/V (+3.82%) |
| Plate resistance | 2.600 kΩ | 3.067 kΩ (+17.97%) | 2.704 kΩ (+4.02%) |
| Amplification factor | 33.0 | 35.097 (+6.36%) | 35.097 (+6.36%) |

The normalization reduces the current, gm and rp discrepancies at this one point, but it does not correct the model's amplification-factor mismatch. It also does not prove that the curvature or slopes away from the single point are accurate.

## 5. Candidate DC operating-point sensitivity

| Quantity | Original Koren | KG1-normalized Koren |
|---|---:|---:|
| Differential-pair common cathode | 1.9708 V | 2.0660 V |
| Pair current per triode | 8.1136 mA | 8.1136 mA |
| Pair plate voltage | 98.864 V | 98.864 V |
| Pair (V_{pk}) | 96.8932 V | 96.7980 V |
| Pair plate dissipation | 0.7862 W | 0.7855 W |
| Pair local gm | 10.001 mA/V | 10.848 mA/V |
| Pair local rp | 3.424 kΩ | 3.131 kΩ |
| Follower cathode | 100.161 V | 100.268 V |
| Follower current | 10.016 mA | 10.027 mA |
| Follower (V_{gk}) | −1.297 V | −1.404 V |
| Follower (V_{pk}) | 79.839 V | 79.732 V |
| Follower plate dissipation | 0.7997 W | 0.7996 W |
| Follower cathode-resistor dissipation | 1.003 W | 1.005 W |

The scalar normalization has only a modest effect on the nominal DC currents and dissipation in this candidate because the ideal tail current fixes the pair's total current and the follower cathode resistor largely sets its current. It changes local gm/rp values that directly influence gain, output impedance, distortion and mismatch sensitivity.

## 6. Engineering interpretation

1. **The original model is not adequate for unqualified performance claims.** Its published-point errors are material, particularly in (g_m) and (r_p).
2. **A one-point KG1 adjustment is not a model validation.** It simply forces one current datum to agree. The fitted model still differs from JJ's published gm, rp and μ.
3. **Do not substitute the normalized values silently.** Both parameter sets are retained for sensitivity comparison; neither is selected as the design model.
4. **No THD/CMRR recalculation is promoted from this fit.** The previous nonlinear THD and mismatch results remain conditional on the original model and ideal tail source.
5. **The next defensible step is curve digitization.** Digitize multiple JJ plate-characteristic points at several grid voltages and transfer-curve points at the published anode voltages. Fit/validate against a subset and reserve independent points for residual assessment. Include graph-reading uncertainty and avoid claiming manufacturer tolerances from typical curves.

## 7. Safety and reliability

This calculation does not change the hazardous B+ architecture or establish safety. The 180 V rail remains an unapproved analytical assumption. All physical construction, mains/B+ work and energized measurements require competent personnel, suitable rated equipment, safe discharge and voltage verification. Protective earth must remain bonded.

## 8. Verification and limitations

**Performed:** analytical Koren-equation evaluation, one-parameter KG1 normalization, and re-solution of the candidate differential-pair and follower DC operating points using the normalized and original parameter sets.

**Not performed:** JJ graph digitization, nonlinear curve fitting, independent validation, LTspice/SPICE simulation, Monte Carlo, physical tube measurement, hardware work, qualified safety review, component selection, PSU architecture selection, topology approval or G1 closure.

G1 remains OPEN.


## Independent equation re-execution — 2026-11-30T17:29:00+02:00

- [x] Independently re-evaluated the repository's stated Koren equations and DC root equations in Python using the recorded model parameters and candidate assumptions; this was an independent equation re-execution, not execution of the committed script from a clean checkout.
- [x] Reproduced the original typical-point result: 13.226126 mA, 11.442879 mA/V, 3.067182 kΩ and μ=35.09739.
- [x] Reproduced the one-point normalized KG1=173.4386 and the candidate DC points: pair cathode 2.066027 V; follower cathode 100.267610 V; follower current 10.026761 mA.
- [x] Cross-checked the unnormalized candidate: pair cathode 1.970795 V; follower cathode 100.161206 V; follower current 10.016121 mA.
- [ ] The committed script itself has not been run from a clean checkout. Multi-point curve digitization, fitting and independent validation remain blocked by the absence of a calibrated numerical curve dataset.
- [ ] No SPICE simulation, physical measurement or design approval occurred.

This re-execution confirms the recorded arithmetic only. It does not improve the model's evidence status or validate the one-point-normalized model.
