# G2/G3 — D-026/ECC99 Coupled Koren Grid-Current Cascade

**Revision:** 0.1  
**Recorded:** 2026-12-03  
**Status:** Coupled analytical phase-domain calculation; C1–C4 converge in the selected model; C4 remains model-dependent  
**Affected requirements:** PH-003, PERF-003, PERF-005, PERF-011; G2/G3/G4 interfaces  
**Calculation:** `analysis/phono/d026_ecc99_grid_current_coupled_cascade.py`

## 1. Objective and correction

Integrate the existing generic Koren grid-current branch into the D-026 coupled nonlinear solver. This supersedes the plate-only C4 extrapolation in `docs/G2_G3_D026_ECC99_CORRECTED_SOURCE_CASCADE_REV0_2.md` for the four source-level cases listed below.

The model branch is already present in `simulation/models/JJ_Triodes_Koren.lib`:
- internal grid resistance `RGI=2 kΩ` in the JJ-ECC83S instance;
- diode `DX` with `IS=1 nA`, `RS=1 Ω`, `CJO=10 pF`, `TT=1 ns`;
- the generic `TRIODE` subcircuit connects this diode from its internal grid node to cathode.

This calculation uses the quasi-static diode law at an assumed 27 °C (`VT=25.85 mV`). `CJO` and `TT` are dynamic terms and are not represented in this quasi-static calculation. The external follower grid stopper is 1.0 kΩ and the grid return is 1.0 MΩ, matching the integrated D-026 AC interface case. The D-026 output-stage input load remains 1.0 MΩ.

## 2. Coupled equations and implementation

The phase solver simultaneously solves six unknowns: first cathode voltage, follower cathode voltage, first-stage plate current, second-stage plate-feed current, second-stage cathode voltage and follower external-grid voltage.

The coupled current equations include:
1. First-stage cathode and global-feedback KCL.
2. First- and second-stage Koren plate-current constitutive equations.
3. Second-stage plate KCL, including current delivered through the 1 kΩ stopper.
4. Second-stage cathode KCL, including the grid-current return through the cathode.
5. Follower cathode KCL, including both plate current and grid current.
6. Follower grid-node KCL: stopper current equals 1 MΩ grid-return current plus Koren diode current.

The internal diode branch is solved from:
[
I_g = I_S\left[exp\left(\frac{V_{gk}-I_g(R_{GI}+R_S)}{V_T}\right)-1\right]
]
for positive grid-to-cathode voltage. Reverse current is neglected as immaterial to the reported operating cases. The external stopper and 1 MΩ return are explicitly included; the grid-current branch is not merely post-processed against the former plate-only waveform.

The solver uses phase-to-phase continuation and least-squares residual tolerance (10^{-8}) A. The maximum residual observed in the reported 1024/2048-phase runs is below (1.3\times10^{-10}) A.

## 3. Corrected source levels and results

Source-to-D-026 gain remains (0.395661/1.746541=0.226539772) V/V. The corrected phono source levels are unchanged.

| Case | Cartridge / ratio / load | Source (V RMS) | D-026 out (V RMS) | D-026 H2–H10 | RCA out (V RMS) | RCA H2–H10 |
|---|---|---:|---:|---:|---:|---:|
| C1 | DL-103 / 1:16 / 100 Ω | 1.9951 | 6.115005 | 0.0164737% | 5.698665 | 0.0193136% |
| C2 | Quintet Red / 1:16 / 40 Ω | 3.7624 | 11.530540 | 0.0327217% | 10.744340 | 0.0369566% |
| C3 | Quintet Red / 1:16 / 100 Ω | 4.3080 | 13.201960 | 0.0383486% | 12.301221 | 0.0426176% |
| C4 | Quintet Red / 1:32 / 40 Ω | 7.8854 | 24.135187 | 0.1583017% | 22.477507 | 0.1116866% |

Values are 2048-phase results. H2–H10 uses the repository's existing FFT convention. These are 1 kHz quasi-static model calculations, not acceptance measurements.

## 4. Grid-current and model-domain checks

| Case | D-026 follower Vgk min..max (V) | Peak Ig (µA) | Positive-grid phase fraction |
|---|---:|---:|---:|
| C1 | −1.109975..−0.439582 | 0 | 0% |
| C2 | −1.441477..−0.163842 | 0 | 0% |
| C3 | −1.551309..−0.080666 | 0 | 0% |
| C4 | −2.678134..+0.416359 | 64.952 | 28.955% |

For C1–C3, the follower remains at negative grid-to-cathode voltage; the diode branch is effectively off. The small differences from revision 0.2 arise from explicitly including the external grid stopper and grid-return current in the coupled node equations.

For C4, the solver now converges with the grid-current branch active. The grid current reaches approximately 64.95 µA peak and flows for approximately 28.96% of the phase samples. The previous plate-only extrapolation is superseded. The resulting C4 values are a grid-current-inclusive model estimate, not a validated physical prediction: the generic diode parameters are not a measured JJ ECC83S grid-current characteristic, and the complete large-signal model has not been validated against tube data.

The ECC99 grid remains negative in all four cases; its Vgk range is −6.210..−1.830 V in C4. ECC99 grid current is therefore not activated in this calculation. No grid-current branch is added to the first two ECC83 gain stages; their calculated grid-to-cathode voltages remain negative over these cases.

## 5. Numerical convergence and output-stage checks

1024-to-2048 phase changes:
- D-026/RCA RMS changes are below (1.0\times10^{-7}) V for each case.
- H2–H10 THD changes are below (2.0\times10^{-6}) percentage points.
- Maximum coupled-equation residual is below (1.3\times10^{-10}) A.

At 2048 phases, the modeled ECC99 per-section average/peak plate dissipation is:
- C1: 2.664/2.788 W;
- C2: 2.645/2.866 W;
- C3: 2.636/2.885 W;
- C4: to be read from the reproducible script output; this report does not promote the previous grid-current-free dissipation value.

These are Koren model outputs only. They do not establish thermal margin or rating compliance under tolerance, tube/section spread, ageing or faults.

## 6. Limitations and disposition

- Third-party Koren model, not JJ-supplied or JJ-endorsed; grid-diode parameters are generic.
- Diode temperature is assumed 27 °C; temperature dependence and diode parameter spread are not swept.
- Quasi-static 1 kHz calculation; no SPICE/transient analysis, interelectrode-capacitance current, coupling-capacitor transient or frequency-dependent grid-current behavior.
- No tube/section spread, ageing, noise, PSU/heater coupling, channel interaction, parasitic network or measured tube grid-current data.
- The 1 kΩ stopper and 1 MΩ grid return are the existing candidate interface values, not newly approved component decisions.
- No LL1941 physical measurement, hardware test, performance verification or safety validation.

**Disposition:** the former C4 plate-only extrapolation is superseded by a coupled grid-current-inclusive model calculation. All four phase-domain cases converge at 1024/2048 samples. C1–C3 remain in negative-grid operation. C4 now includes a finite grid-current branch and has a converged model result, but remains provisional pending validation of the generic diode representation against a suitable tube-specific source or measured characteristic. G2 remains OPEN.
