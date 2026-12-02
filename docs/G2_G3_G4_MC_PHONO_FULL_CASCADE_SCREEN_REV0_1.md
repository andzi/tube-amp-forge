# G2/G3 — Corrected MC Phono-to-RCA Nonlinear Cascade Screen

**Revision:** 0.1  
**Recorded:** 2026-12-02  
**Status:** Analytical nonlinear quasi-static cascade; proposal only  
**Affected requirements:** PH-003, PERF-002/003/004/005, PERF-011; G2/G3/G4 interfaces  
**Calculation:** `analysis/phono/phono_to_line_full_cascade_selectable_load.py`

## 1. Objective

Carry the corrected E96-load 5× MC phono outputs through the existing D-026 ECC83 global-feedback line stage and independent-cathode ECC99 RCA output-stage model. This checks whether the 5× cartridge stress cases can be propagated through the currently proposed line/output chain without inventing results for cases where the D-026 phase solver cannot find a solution.

## 2. Inputs and method

- Phono output levels are from `docs/G2_MM_FULL_CHAIN_SELECTABLE_LOAD_1KHZ_SCREEN_REV0_1.md`.
- D-026 source-to-grid gain is taken from the existing combined MNA/cascade reference, with 975 kΩ D-026 output-stage input loading (two 1.95 MΩ ECC99 grid returns in parallel).
- D-026 nonlinear model: existing two-stage ECC83S global-feedback phase solver.
- RCA output model: independent-cathode parallel ECC99 proposal, two 5.6 kΩ cathode branches, 22 Ω ballast each, common +96.4099 V grid reference, 10 kΩ output load.
- The D-026 output waveform is AC-coupled to the ECC99 input; the ECC99 phase solver evaluates both branches.
- 512 phase samples for the table; 512/1024 repeat for the highest successfully solved 1:16 Quintet Red case.
- The phono 5× stress multiplier remains an engineering assumption, not an approved groove-velocity requirement.

All models are third-party Koren fits and quasi-static phase solvers. No grid-current law or transient coupling-capacitor model is present.

## 3. Results

| Cartridge | Ratio | Load | Phono source (V RMS) | D-026 output (V RMS) | RCA output (V RMS) | RCA H2–H10 THD | ECC99 Vgk range (V) | ECC99 max Ia/section (mA) | ECC99 max Pd/section (W) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DL-103 | 1:16 | 100 Ω | 1.9801 | 6.0826 | 5.6903 | 0.02119% | −4.464 to −3.372 | 19.757 | 2.798 |
| DL-103 | 1:16 | 500 Ω | 2.6029 | 7.9956 | 7.4798 | 0.02798% | −4.641 to −3.204 | 20.336 | 2.828 |
| DL-103 | 1:32 | 100 Ω | 4.0326 | 12.3864 | 11.5861 | 0.04401% | −5.052 to −2.822 | 21.667 | 2.887 |
| DL-103 | 1:32 | 500 Ω | 5.2503 | 16.1248 | 15.0812 | 0.05850% | −5.409 to −2.500 | 22.800 | 2.925 |
| Quintet Red | 1:16 | 40 Ω | 3.7553 | 11.5347 | 10.7897 | 0.04083% | −4.971 to −2.896 | 21.409 | 2.877 |
| Quintet Red | 1:16 | 100 Ω | 4.2986 | 13.2031 | 12.3498 | 0.04709% | −5.129 to −2.752 | 21.915 | 2.897 |
| Quintet Red | 1:16 | 500 Ω | 4.6182 | 14.1843 | 13.2672 | 0.05085% | −5.222 to −2.667 | 22.212 | 2.907 |
| Quintet Red | 1:32 | 40 Ω | 7.8856 | No D-026 solution | — | — | — | — | — |
| Quintet Red | 1:32 | 100 Ω | 8.7495 | No D-026 solution | — | — | — | — | — |
| Quintet Red | 1:32 | 500 Ω | 9.2737 | No D-026 solution | — | — | — | — | — |

The three 1:32 Quintet Red rows fail in the D-026 phase solver before the ECC99 output model is reached. They are not assigned guessed RCA outputs.

## 4. Cross-checks and operating margins

- For Quintet Red / 1:16 / 500 Ω, the 512-phase result is 13.267194856 V RMS RCA output and 0.050849070% H2–H10 THD.
- The 1024-phase repeat is 13.267194856 V RMS and 0.050849070% THD; differences are below 3.1×10⁻¹¹ percentage points in THD and 3×10⁻¹² V in output RMS.
- All solved ECC99 grid-to-cathode trajectories remain negative in this Koren model.
- Maximum modeled ECC99 plate dissipation is 2.925 W/section (DL-103 1:32 / 500 Ω), below the conservative 3.5 W/section working screen by 0.575 W. This margin excludes tube spread, model uncertainty, thermal conditions, ageing and all startup/fault behavior.

The table's RCA output levels exceed the project's 5 V RMS connector test point in several cases. The 0.100% THD limit at 5 V must not be extrapolated as a formal acceptance limit at these higher levels; the table is a stress-case characterization only.

## 5. Engineering interpretation

1. The 1:16 configurations for both cartridges remain numerically solvable through D-026 and the ECC99 RCA output model at the 5×, 1 kHz stress point. This does not establish full-band overload capability.
2. The 1:32 DL-103 cases are numerically solvable, but the 500 Ω case drives the RCA output to about 15.08 V RMS and ECC99 plate dissipation to 2.925 W/section. The LL1941 1:32 loaded low-frequency response remains unsubstantiated.
3. All 1:32 Quintet Red cases exceed the present D-026 solver's demonstrated feasible source range at maximum volume. They cannot be treated as passing overload cases without a robust re-solve or revised gain/attenuation condition.
4. The 1:16 Quintet Red 500 Ω case is the highest solved 1:16 stress point: 13.27 V RMS RCA output, 0.05085% modeled THD and 2.907 W ECC99 plate dissipation per section. This is below the conservative 3.5 W/section model screen but leaves limited uncertainty margin.
5. The 1:16 ratio remains the preferred LL1941 candidate pending physical loaded-response measurements. No ratio or load is approved.

## 6. Limitations

- Quasi-static 1 kHz Koren models only; no frequency-dependent RIAA overload, warp/subsonic or high-frequency groove-velocity analysis.
- No physical grid-current/conduction model, grid stopper voltage drop, clipping recovery or coupling-capacitor transient.
- No transformer Lm, leakage inductance, distributed capacitance, core loss or saturation.
- No tube/section spread, ageing, microphonics, thermal coupling, supply impedance or tolerance Monte Carlo.
- The D-026 solver's no-solution result depends on its bounded cathode-node variables and numerical convergence. It is not a measured physical failure or a validated overload threshold.
- No SPICE simulation, physical measurement, safety review or performance verification.

**Disposition:** useful cross-stage analytical warning and comparison only. Complete full-band nonlinear verification, actual LL1941 loaded measurements, ECC99 thermal/tolerance review and volume-code analysis remain open. No circuit, ratio, load or gate is approved.

## 7. Upstream input-network correction — affected cascade rows superseded (2026-12-02)

The LL1941 complete-interface load model has been corrected to use the actual 49.3 kΩ connector resistor with the coupled 1 MΩ grid-return branch (approximately 47 kΩ effective at 1 kHz). The old Section 3 cascade rows for the following source cases are therefore superseded and must not be used as current results:
- DL-103, 1:16 / 100 Ω;
- Quintet Red, 1:16 / 40 Ω;
- Quintet Red, 1:16 / 100 Ω;
- Quintet Red, 1:32 / 40 Ω.

The corrected upstream 5× phono output RMS values are 1.9951 V, 3.7624 V, 4.3080 V and 7.8854 V respectively. The D-026/ECC99 cascade has **not** been rerun at these four corrected source levels in this revision. The remaining cascade table rows retain their prior input levels. No downstream output or THD values are inferred by scaling the previous nonlinear results.

The four affected cases must be rerun through the existing D-026/ECC99 nonlinear cascade before using their downstream RMS, distortion, tube dissipation or margin results. This correction does not change the qualitative solver-domain warning for 1:32 Quintet Red, but the numerical cascade table is not complete for the corrected input network. No SPICE simulation, physical measurement or gate closure is claimed.
