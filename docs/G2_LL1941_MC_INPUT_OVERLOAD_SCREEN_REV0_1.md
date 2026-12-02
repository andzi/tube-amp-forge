# G2 — LL1941 SUT / MM Input Overload Screen

**Revision:** 0.1  
**Recorded:** 2026-11-30T23:55:00+02:00 (Europe/Vilnius)  
**Status:** First-order 1 kHz grid-current boundary screen; proposal  
**Gate:** G2 PHONO MM/MC — OPEN

## 1. Objective

Check whether the loaded LL1941 1:16 and 1:32 MC configurations drive the first E88CC input stage and the following E88CC RIAA follower into a plausible grid-current region at elevated groove-velocity signals. This closes part of the overload question identified in the LL1941 loaded screen; it does not replace full nonlinear transient analysis.

## 2. Inputs

- LL1941 loaded secondary signal at the 47 kΩ secondary load, from the existing DCR-inclusive model:
  - Denon DL-103, 1:16: 3.899 mV RMS at 1 kHz.
  - Ortofon Quintet Red, 1:16: 7.610 mV RMS.
  - Ortofon Quintet Red, 1:32: 13.726 mV RMS.
- First-stage E88CC Q1 small-signal loaded gain at 1 kHz: 19.0947 V/V (25.618 dB).
- Q2 E88CC follower nominal \(V_{gk}=-1.6465\ \mathrm{V}\).
- A 5× cartridge-output multiplier is used as a high-groove-velocity stress case (25 cm/s equivalent for a cartridge specified at 5 cm/s). This is an engineering stress assumption, not an approved groove-velocity requirement.
- The 1 kHz small-signal gain is assumed linear up to the estimated Q2 grid-current boundary. This assumption is checked only as a boundary screen, not as a nonlinear simulation.

## 3. Corrected Q2 instantaneous Vgk method

The earlier boundary calculation assumed that the Q2 cathode remained fixed while the full Q1 plate signal appeared at the Q2 grid. Q2 is an E88CC cathode follower; its cathode follows the grid. Its instantaneous grid-to-cathode voltage must be calculated as:

\[
v_{gk,Q2}(t)=V_{gk,Q2}+v_{g,Q2}(t)-v_{k,Q2}(t)
\]

The checked-in quasi-static calculation in analysis/phono/e88cc_mm_two_stage_headroom.py solves both the Q1 common-cathode stage and the loaded Q2 follower at each phase, then evaluates the actual grid-minus-cathode voltage. This is more appropriate than applying the full grid voltage to the DC Vgk. The Koren model still omits physical grid current and is not validated across the full waveform.

## 4. Corrected results at 4× and 5× reference signal

| Cartridge / ratio | Q2 maximum Vgk at 4× | Q2 maximum Vgk at 5× |
|---|---:|---:|
| DL-103, 1:16 | −1.626 V | −1.621 V |
| Quintet Red, 1:16 | −1.607 V | −1.598 V |
| Quintet Red, 1:32 | −1.576 V | −1.558 V |

At the 5× stress level, all three cases remain below the approximate Vgk=0 marker in the Q2 model. The previous values (−1.120 V, −0.619 V and +0.207 V) are invalid because they treated the Q2 cathode as fixed. In particular, the prior claim that Quintet Red 1:32 crosses the Q2 positive-grid boundary is withdrawn.

The Q2 cathode tracking is strong: at 5× the grid waveform is substantially followed by the cathode, so only the grid-minus-cathode difference changes Vgk. These are nominal Koren-model results and do not establish a safe groove-velocity limit or account for tube variation, grid current, nonlinear compression or frequency-dependent RIAA behavior.

## 5. Q1 input-grid check

The Q1 E88CC input triode has nominal \(V_{gk}=-2.447\ \mathrm{V}\). The same phase-resolved Q1 calculation gives maximum Vgk values of approximately −2.410 V for Quintet Red 1:16 at 5× and −2.380 V for 1:32 at 5×. Q1 and Q2 both remain below the approximate Vgk=0 marker in this 1 kHz calculation. The post-RIAA Q3 stage was closer in the earlier ECC99-final-follower candidate screen. In the current ECC83S-Q4 candidate, the corrected E96 full-chain screen finds Q4 closer than Q3; see docs/G2_MM_FULL_CHAIN_SELECTABLE_LOAD_1KHZ_SCREEN_REV0_1.md.

## 6. Engineering disposition

**Recommendation:** retain LL1941 1:16 as the conservative shared default candidate because it accommodates both cited cartridge loading recommendations, including the DL-103. The corrected 1 kHz Q1/Q2 screen does not show a positive-grid boundary crossing at 5× for Quintet Red 1:32. Therefore, 1:32 should not be rejected on the former Q2 grid-boundary calculation. It remains a conditional higher-gain option, not selected for either cartridge. The corrected E96 full-chain screen identifies a D-026 solver-domain warning for Quintet Red 1:32 at 5×, while the corrected complex-load sweep identifies substantial high-frequency capacitive loading for 1:32 DL-103. Full-band overload, measured transformer response, noise and line-stage checks remain required. Under the fixed 47 kΩ baseline used in this screen, the 1:32 DL-103 load was below the manufacturer's ≥100 Ω recommendation; this conclusion does not apply to the corrected E96 100 Ω/500 Ω networks and is superseded by the 2026-12-02 addendum below.

This is an engineering recommendation, not an approved transformer ratio, relay scheme, MC loading requirement or final overload limit.

## 7. Limitations and required follow-on

- The 5× stress multiplier is an explicit assumption; establish the actual cartridge/groove-velocity envelope before assigning an acceptance limit.
- The Q1 gain is small-signal at 1 kHz; no nonlinear waveform or transient simulation was performed.
- The Koren triode model used for the DC/gain calculation does not represent grid current, grid conduction or realistic clipping recovery.
- No low-frequency RIAA boost, warp/subsonic content, high-frequency groove velocity, transformer core saturation, leakage inductance, winding capacitance or frequency-dependent cartridge impedance is included.
- The Q2 grid/cathode operating point uses a model with material E88CC mismatch against JJ typical data.
- The downstream Q3/Q4 stages, RIAA network and line-stage overload limits still require full-chain transient analysis.
- No LTspice/SPICE run, physical measurement or hardware test is claimed.

## 8. Sources and calculation provenance

- LL1941 loaded secondary signals and cartridge loading: docs/G2_LL1941_LOADED_MC_SUT_SCREEN_REV0_2.md and analysis/phono/ll1941_loaded_screen.py.
- Q1/Q2 operating points and loaded gain: docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md and analysis/phono/mm_full_chain_ac_response.py.
- Cartridge reference outputs and recommended loads: manufacturer data cited in docs/G2_MC_TOPOLOGY_COMPARISON.md.

**Evidence classification:** manufacturer cartridge/transformer data; analytical Koren-model operating point and small-signal gain; assumed 5× overload stress; engineering recommendation. No simulation or measurement is claimed.


## Cathode-follower tracking correction — 2026-12-01

The earlier Section 3–6 Q2 boundary values treated the Q2 cathode as fixed. The corrected phase-resolved calculation evaluates Q2 Vgk from the instantaneous grid and cathode voltages. At the 5× Quintet Red / LL1941 1:16 case, Q2 maximum Vgk is −1.598 V; at 1:32 it is −1.558 V. Both remain negative in this 1 kHz model. The prior 1:32 positive-grid failure and the derived 4.44× boundary multiplier are withdrawn.

The full-chain correction in docs/G2_ECC99_PHONO_FULL_CHAIN_1KHZ_HEADROOM_SCREEN_REV0_1.md additionally shows that Q3 is the closest stage to Vgk=0 for these candidate cases, not Q2. No final overload limit or SUT ratio is approved.


## Corrected E96 selectable-load supersession — 2026-12-02

Sections 2–5 remain a valid fixed-47-kΩ baseline screen only. They must not be used as the current result for the corrected selectable E96 load networks.

- The complete-interface selectable-load Q1/Q2 results are in `docs/G2_LL1941_E96_SELECTABLE_LOAD_Q1_Q2_HEADROOM_REV0_1.md`.
- The corrected four-triode 1 kHz full-chain results are in `docs/G2_MM_FULL_CHAIN_SELECTABLE_LOAD_1KHZ_SCREEN_REV0_1.md`.
- For the corrected 1:32 DL-103 networks, the 1 kHz cartridge-referred real impedance is approximately 101.8 Ω at the 100 Ω setting and 501 Ω at the 500 Ω setting. Therefore, the earlier statement that 1:32 DL-103 is categorically below the manufacturer's ≥100 Ω recommendation solely because of the fixed 47 kΩ baseline is withdrawn.
- These are not broadband resistive loads: at 20 kHz the nominal cartridge-referred magnitude is approximately 70 Ω for 1:32/100 Ω and 94 Ω for 1:32/500 Ω. See `docs/G2_LL1941_FREQUENCY_DEPENDENT_LOAD_SWEEP_REV0_1.md` and the DCR/temperature tolerance extension.
- The 1:32 Quintet Red 5× cases are not a maximum-volume overload pass: the current D-026 phase solver fails to find a solution for the corrected E96 inputs. See `docs/G2_G3_D026_PHONO_STRESS_FEASIBILITY_REV0_1.md` and `docs/G2_G3_G4_MC_PHONO_FULL_CASCADE_SCREEN_REV0_1.md`.
- The 1:16 connection remains the conservative default candidate. The 1:32 connection remains conditional on measured LL1941 loaded response, complex cartridge loading, and a robust D-026/ECC99 full-chain overload result.

The previous 1:32 positive-grid claim for Q2 remains withdrawn. The newer D-026 no-solution result is a separate numerical model-domain warning, not a physical hardware failure. No ratio, load or gate is approved by this addendum.

## 9. Physical MM input termination clarification — 2026-12-02

The fixed-47-kΩ comparison in Sections 2–5 is a historical sensitivity case, not the physical MM input resistor value. The candidate input uses 49.3 kΩ at the common phono input node; together with the coupled 1 MΩ grid-return branch through 2.2 µF this gives approximately 47 kΩ effective resistive termination at 1 kHz. The current selectable-load calculations use that physical 49.3 kΩ resistor and the corrected E96 branches. The 1:16 / 100 Ω label is 59 kΩ ∥ 49.3 kΩ, giving 104.571 − j1.364 Ω at 1 kHz; the corrected DL-103 1:16 / 100 Ω Lm requirement is 0.463302 H.

Use the current corrected E96 reports for any design decision. The older fixed-47-kΩ signal result must not be used as the current 1:16 / 100 Ω input result. No new physical overload evidence is claimed.
