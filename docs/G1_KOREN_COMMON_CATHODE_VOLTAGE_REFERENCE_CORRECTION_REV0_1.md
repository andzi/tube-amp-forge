# G1/G2 Koren Model — Common-Cathode Voltage-Reference Correction

**Created:** 2026-11-30T09:46:00+02:00  
**Revision:** 0.1  
**Status:** Engineering calculation correction; affected candidate results recalculated, no topology approved  
**Gate:** G1 OPEN; G2 analyses remain preliminary  
**Affected requirements:** SYS-002, OUT-002, OUT-006, OUT-007, PERF-007, PH-001/002/005, PSU-001/002, SAFE-001–004  
**Primary model source:** `simulation/models/JJ_Triodes_Koren.lib`  
**Primary tube source:** JJ Electronic, E88CC datasheet, https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf

## 1. Finding

A voltage-reference error was found in the common-cathode operating-point helper functions. The Koren triode subcircuit defines its anode voltage as:

[
V(1,3)=V_{plate}-V_{cathode}=V_{pk}
]

The analytical helper accepts this value as its first argument. However, the common-cathode solvers in two scripts passed the plate voltage relative to ground, (V_p), rather than the plate-to-cathode voltage, (V_p-V_k).

The incorrect calculation was:

[
I_a=I_{Koren}(V_p,-V_k)
]

The corrected calculation is:

[
I_a=I_{Koren}(V_p-V_k,-V_k)
]

This is a genuine calculation error. It is not a change to the tube model, the manufacturer data or any approved requirement.

## 2. Scope and audit

Affected scripts, corrected in the repository:
- `analysis/models/validate_jj_koren_models.py`: common-cathode candidate solver now uses (V_p-V_k). Its published typical-point comparisons were already correct because the datasheet (U_a) input is plate-to-cathode voltage.
- `analysis/phono/mm_stage_operating_point.py`: E88CC input and ECC83S post-RIAA common-cathode operating points now use (V_p-V_k). Cathode-follower solvers were already correct.
- `analysis/xlr/ecc88_diff_pair_cmrr_mismatch.py`: updated local ECC88 (g_m), (r_p) and tail-impedance cases from the corrected pair operating point.

Reviewed and not affected:
- `analysis/line_stage/ecc83_line_stage_quasistatic.py` explicitly calculates (V_{PK}=V_P-V_{K1}) before calling the Koren current law.
- `simulation/models/JJ_Triodes_Koren.lib` uses the SPICE node voltage (V(plate,cathode)) directly and is unchanged.
- `simulation/phono/mm_phono_candidate.cir` and `simulation/line_stage/ecc83_line_stage_candidate.cir` instantiate that subcircuit; their equations inherently use plate-to-cathode voltage. Neither netlist has been run in LTspice.
- The JJ datasheet typical-point comparison values in the model-validation script remain unchanged; their stated anode voltages are already referred to the cathode.

## 3. Corrected active ECC88 differential-pair point

Calculation assumptions retained from the unapproved candidate:
- B+ = 180 V;
- plate resistor = 10.000 kΩ per triode;
- grids = 0 V DC;
- ideal tail current = 16.2272 mA per channel;
- symmetrical branch current = 8.1136 mA per triode;
- JJ-E88CC third-party Koren model parameters unchanged.

Plate voltage:

[
V_p=180-(8.1136;mA)(10.000;kOmega)=98.864;V
]

Solve the corrected Koren equation for (V_k):

[
I_{Koren}(98.864-V_k,-V_k)=8.1136;mA
]

Corrected result:

| Quantity | Corrected value |
|---|---:|
| Plate voltage relative to ground | 98.864 V |
| Common cathode voltage | 1.970795 V |
| Plate-to-cathode voltage | 96.893205 V |
| Grid-to-cathode voltage | −1.970795 V |
| Anode current per triode | 8.1136 mA |
| Plate dissipation per triode | 0.78615 W |
| Local (g_m) | 10.00079 mA/V |
| Local (r_p) | 3.42379 kΩ |
| Local (mu=g_mr_p) | 34.2406 |

At the previously documented point (V_k=2.0284;V), the corrected Koren equation predicts only approximately 7.528 mA, not the imposed 8.1136 mA. The previous operating point was therefore internally inconsistent. The old values are superseded in the active ECC88 operating-point document.

The cathode-follower operating point was not changed: its solver already used (V_{pk}=V_B-V_k).

## 4. Tail-network consequences

Using the corrected common-cathode node and 16.2272 mA tail current:

[
R_{tail,DC}=rac{1.970795}{0.0162272}=121.46;Omega
]

[
P_{tail}=1.970795(16.2272;mA)=31.96;mW
]

The corrected first-order tail-impedance screen using (g_m=10.00079;mS) is:
- 60 dB: (Z_{tail}approx 50.0;kOmega);
- 80 dB: (Z_{tail}approx 500;kOmega).

For the illustrative MPSA42 model case, with (V_{CE}=1.9708;V):
- (r_oapprox(9.2909+1.9708)/16.2272;mA=694.0;Omega);
- emitter-degenerated low-frequency tail impedance (approx135.2;kOmega);
- revised (C_{JC,eff}approx6.40;pF);
- simplified 20 kHz tail impedance (approx122.0;kOmega).

These remain unvalidated third-party-model calculations, not a guaranteed transistor specification or complete-stage impedance prediction.

## 5. CMRR mismatch screen consequence

The three-node small-signal differential-pair model has been updated with the corrected local (g_m=10.00079;mS), (r_p=3.42379;kOmega), and the revised 20 kHz tail estimate of 122.0 kΩ.

Selected corrected results:

| Illustrative mismatch | Corrected pair CMRR |
|---|---:|
| Plate loads ±1% | 101.99 dB |
| Triode (g_m) mismatch ±1% | 60.23 dB |
| Triode (g_m) mismatch ±5% | 46.23 dB |
| Triode (r_p) mismatch ±5% | 46.30 dB |
| Plate loads ±1% plus (g_m) mismatch ±1% | 64.35 dB |

The earlier ±1% (g_m) result of 64.43 dB and ±5% result of 50.43 dB are superseded. The correction materially changes the mismatch sensitivity conclusion. This is still a simplified linearized pair calculation with illustrative mismatches and a real-valued tail impedance; it is not complete XLR CMRR or a tube-production guarantee.

## 6. G2 MM stage consequence

The corrected common-cathode operating points are recorded in `docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md` revision 0.2:

| Stage | Earlier point | Corrected point |
|---|---|---|
| E88CC input current | 1.647 mA | 1.631 mA |
| E88CC input plate voltage | 85.27 V | 86.87 V |
| E88CC input cathode voltage | 2.471 V | 2.447 V |
| ECC83S post-RIAA current | 0.702 mA | 0.700 mA |
| ECC83S post-RIAA plate voltage | 123.58 V | 124.06 V |
| ECC83S post-RIAA cathode voltage | 1.053 V | 1.049 V |

The corrected aggregate results are approximately:
- net MM phono gain at 1 kHz: 41.34 dB (previously 41.35 dB);
- stereo phono B+ current: 32.69 mA (previously 32.73 mA).

The small-signal gain allocation is essentially unchanged. This does not close G2 or establish overload, THD, noise or RIAA compliance.

## 7. Sources, limitations and verification

**Source:** JJ Electronic E88CC manufacturer datasheet, official PDF linked above. The datasheet gives the typical point and printed transfer/plate characteristic graphs. The present correction uses the published typical-point/model equations and does not claim that the graph has been numerically digitized or that the third-party Koren model is curve-validated.

**Performed:** analytical re-solution of the active ECC88 pair, recalculation of the affected tail arithmetic and mismatch screen, correction of two common-cathode helper scripts and the local mismatch parameter set, and revision of dependent operating-point notes.

**Not performed:** numerical JJ curve digitization, model fitting, LTspice/SPICE simulation, Monte Carlo, physical tube measurements, hardware work, safety review or architecture approval.

The 180 V B+ assumption, ideal tail current, negative rail, MPSA42 candidate, active XLR topology and CMRR screens remain proposals. PSU architecture remains unknown and separate. G1 remains OPEN.
