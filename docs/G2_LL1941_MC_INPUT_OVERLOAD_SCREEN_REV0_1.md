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

## 3. Q2 positive-grid boundary

The approximate onset boundary for positive grid-to-cathode voltage is \(V_{gk}=0\). The maximum sinusoidal RMS signal at the Q1 grid that would bring the Q2 grid to this boundary is:

\[
V_{in,max}=
\frac{|V_{gk,Q2}|}{\sqrt{2}|A_{v,Q1}|}
=\frac{1.6465}{\sqrt{2}\times19.0947}
=60.97\ \mathrm{mV RMS}
\]

This is an approximate small-signal boundary. Actual grid current begins progressively and depends on tube characteristics; the Koren model used for the gain calculation does not model grid current.

## 4. Results at 4× and 5× reference signal

| Cartridge / ratio | Reference at Q1 grid | Q1 output at 5× | Q2 maximum \(V_{gk}\) at 4× | Q2 maximum \(V_{gk}\) at 5× |
|---|---:|---:|---:|---:|
| DL-103, 1:16 | 3.899 mV RMS | 0.372 V RMS | −1.225 V | −1.120 V |
| Quintet Red, 1:16 | 7.610 mV RMS | 0.727 V RMS | −0.825 V | −0.619 V |
| Quintet Red, 1:32 | 13.726 mV RMS | 1.310 V RMS | −0.164 V | **+0.207 V** |

At the 5× stress level:
- DL-103 at 1:16 remains approximately 1.12 V below the positive-grid boundary.
- Quintet Red at 1:16 remains approximately 0.62 V below the boundary.
- Quintet Red at 1:32 crosses the boundary by approximately 0.21 V. This is a credible grid-current/overload warning, not a validated clipping prediction.

The 1:32 Quintet Red configuration reaches the estimated positive-grid boundary at approximately 4.44× its 5 cm/s reference output (about 22.2 cm/s equivalent). The 1:16 configuration reaches it at approximately 8.01× reference (about 40.1 cm/s equivalent), before allowing for tube spread, Q-point variation, transformer response and nonlinear gain compression.

## 5. Q1 input-grid check

The Q1 E88CC input triode has nominal \(V_{gk}=-2.447\ \mathrm{V}\). At the 5× Quintet Red 1:32 case, its own input grid peak is only approximately 97 mV, so Q1's own positive-grid boundary is not the first limitation in this 1 kHz calculation. Q2's follower grid is the limiting point because Q1 amplifies the cartridge signal by approximately 19.1 V/V before driving Q2.

## 6. Engineering disposition

**Recommendation:** carry LL1941 1:16 as the default MC ratio for both cited reference cartridges. It satisfies the cited cartridge loading recommendations and retains materially more Q2 positive-grid margin for the 5× signal stress case.

Do not carry LL1941 1:32 as the default for the 0.5 mV Quintet Red in the present shared MM front-end. Retain 1:32 only as an optional future setting for lower-output/lower-velocity cases after full overload analysis, or if the first-stage gain/attenuation and buffer architecture is changed and rechecked. The 1:32 DL-103 case is independently unsuitable because its reflected load is below the manufacturer's ≥100 Ω recommendation.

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
