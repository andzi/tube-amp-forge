# G2 MM Phono — Interstage Buffer and RIAA Drive Comparison

**Revision:** 0.2  
**Status:** Engineering proposal; no topology or operating point approved  
**Gate:** G2 phono  
**Date:** 2026-11-29

## 1. Objective

Determine whether the ECC83S first gain stage should drive the passive RIAA network directly or through an E88CC cathode follower. The key issue is the RIAA network's sensitivity to the preceding stage's source impedance and tube variation.

Affected requirements: PH-001, PH-002, PH-005, IN-002, SYS-002, PSU-001/002, EMC-001 and PERF-011/012.

## 2. Confirmed inputs and assumptions

- MM phono and three-time-constant RIAA are required.
- Active audio stages remain tube-based.
- A separate filtered phono B+ branch is required.
- The candidate line-stage gain is 10 dB only for preliminary arithmetic.
- JJ ECC83S typical data: 250 V, −2 V, 1.2 mA, gm 1.6 mA/V, rp 62.5 kΩ, μ=100; 6.3 V / 0.30 A heater.
- JJ E88CC typical data: 90 V, −1.3 V, 15 mA, gm 12.5 mA/V, rp 2.6 kΩ, μ=33; 1.5 W maximum anode dissipation, 20 mA cathode current, 220 V anode limit, and polarity-dependent heater-cathode limits of +120 V / −60 V.

These are manufacturer typical/limit data, not guarantees at the candidate operating points below.

## 3. Option A — Drive RIAA directly from the ECC83S plate

The first candidate used a 100 kΩ ECC83S plate resistor and a first-order source resistance of 38.5 kΩ (100 kΩ || 62.5 kΩ). With a 5 pF plate-node capacitance assumption, 22 µF input coupling, 1 MΩ || 100 pF following grid, and 2.2 µF output coupling, the re-synthesized N1 network is:

| Component | Value |
|---|---:|
| R1 | 32.4 kΩ |
| R2 | 5.36 kΩ |
| C1 | 44.2 nF |
| C2 | 15.0 nF |

Analytical nominal result:
- 1 kHz insertion loss: 20.504 dB.
- Maximum normalized error from 10 Hz–50 kHz: 0.0316 dB.

However, this topology is sensitive to the ECC83S plate-source impedance. A 5,000-trial linear-network Monte Carlo with R1/R2/C1/C2 each ±0.1%, source resistance ±10%, source capacitance 5 pF ±2 pF, coupling capacitors ±5%, grid return ±1% and grid capacitance ±20% produced a 99th-percentile worst-case normalized error of approximately **0.416 dB** (maximum 0.432 dB). This is not a tube-model Monte Carlo; the source-impedance envelope is an engineering assumption.

**Disposition:** Retain as a lower-tube-current alternative, but do not prefer it unless the actual ECC83S source impedance is controlled, measured/selected or the RIAA network is trimmed for the installed tube.

## 4. Option B — E88CC interstage cathode follower driving a low-impedance N1 network

Use one E88CC triode per channel as an interstage cathode follower between the first ECC83S gain section and the RIAA network. Use the second triode in the same E88CC envelope as the final phono output buffer after the second ECC83S gain section. This uses both triodes of the existing one-E88CC-per-channel phono allocation; it does not add a tube or heater load, but it increases B+ current.

The low-impedance RIAA source model is:
- E88CC cathode-follower output resistance: 90 Ω (first-order estimate from gm ≈ 11 mA/V at the proposed 12 mA operating current).
- Source-node capacitance: 10 pF (assumption).
- Input coupling: 22 µF.
- Following grid: 1 MΩ || 100 pF.
- Output coupling: 2.2 µF.

Re-synthesized N1 values:

| Component | Value |
|---|---:|
| R1 | 10.2 kΩ |
| R2 | 806 Ω |
| C1 | 293 nF |
| C2 | 100 nF |

Analytical nominal result with the estimated 170 pF ECC83S grid capacitance:
- 1 kHz insertion loss: **20.152 dB**.
- Maximum normalized error from 10 Hz–50 kHz: **0.0372 dB**.

This is close to the Analog Devices N1 reference network (Figure 6-9) but re-synthesized for the stated source/load and coupling-capacitor model. It is not a direct copy of the reference values.

### Tolerance study

The reproducible analysis in `analysis/riaa/buffered_n1_ac_monte_carlo.py` runs 5,000 independent/uniform trials. It varies:
- RIAA R1/R2 and C1/C2 by the specified tolerance scenario;
- source resistance 90 Ω ±25%;
- source capacitance 10 pF ±5 pF;
- 22 µF and 2.2 µF coupling capacitors ±5%;
- 1 MΩ grid return ±1%;
- 170 pF grid capacitance ±20%, representing the ECC83S post-RIAA stage input capacitance estimate.

| RIAA R/C tolerance | P50 worst error | P90 | P95 | P99 | P99.9 | Maximum |
|---|---:|---:|---:|---:|---:|---:|
| 0.1% R / 0.1% C | 0.0370 dB | 0.0520 dB | 0.0557 dB | 0.0614 dB | 0.0663 dB | 0.0701 dB |
| 0.1% R / 1% C | 0.0521 dB | 0.0787 dB | 0.0850 dB | 0.0950 dB | 0.1027 dB | 0.1068 dB |
| 1% R / 1% C | 0.0670 dB | 0.1162 dB | 0.1303 dB | 0.1528 dB | 0.1783 dB | 0.1904 dB |

This study indicates that the low-impedance drive substantially reduces sensitivity to tube/source impedance variation. If a future engineering target of ±0.1 dB is adopted, 0.1% resistors and 0.1% matched/selected capacitors are the safer starting point; 1% capacitors are borderline in this model. No RIAA error limit has yet been approved, so these results do not constitute a requirement pass.

### Candidate E88CC operating point (not load-line verified)

A plausible initial bias target for both E88CC sections is:
- B+ plate rail: 180 V.
- Plate-to-cathode voltage: approximately 99 V.
- Cathode: approximately 81 V.
- Grid DC reference: approximately 79 V (Vgk ≈ −2 V).
- Cathode current: approximately 12 mA per section.
- Cathode resistor to ground: approximately 6.75 kΩ.
- Heater reference: approximately 80 V, giving about 1 V heater-to-cathode difference at the nominal point.

First-order checks:
- Plate dissipation: 99 V × 12 mA = **1.19 W per triode**, below the JJ 1.5 W limit by about 0.31 W.
- Cathode resistor dissipation: 81² / 6.75 kΩ = **0.97 W**; a suitably derated resistor of at least 3 W is a preliminary class, not a final selection.
- Output resistance estimate: 1/gm ≈ 1/0.011 S ≈ **91 Ω**.

The 12 mA / 99 V / −2 V point and gm estimate are extrapolations from the JJ E88CC datasheet curves, not a published typical point. The final point must be established from the actual load line/model and verified against plate dissipation, cathode current, heater-cathode stress, grid current and startup conditions. The 80 V heater reference and 79 V grid-bias reference are architectural assumptions requiring a low-noise bias supply and single-fault review.

## 5. Gain and power consequences

For the representative Ortofon 2M Red (5.5 mV at 1 kHz), the provisional 10 dB net line-stage gain and 2.00 V system reference require 41.2 dB net phono gain. With 20.148 dB RIAA insertion loss, the two ECC83S gain sections must provide approximately **61.35 dB aggregate gain at 1 kHz**, before correcting for the actual E88CC follower gains. A first-stage gain near 29.5 dB would leave about 31.9 dB for the second stage, before those follower corrections. These are gain targets, not verified tube-stage gains.

Using both E88CC triodes per channel at 12 mA changes the phono-buffer B+ current estimate from 16–24 mA stereo (one section per tube at 8–12 mA) to **48 mA stereo** (two sections per tube at 12 mA). The heater load remains 2 × 0.30 A = 0.60 A at 6.3 V because the tube count is unchanged.

With the other existing candidate loads unchanged, the preliminary total B+ current becomes approximately **139–179 mA**, before any optional 0D3/VR150 target-regulator branch. At 245 V this corresponds to approximately 34.1–43.9 W DC. This is not transformer VA and does not include rectifier waveform RMS current, startup or margin. The optional regulator arithmetic in older preliminary power notes must be reconciled separately before relying on its total-current figures.

## 6. Recommendation

Carry **Option B** as the preferred MM/RIAA architecture for the next design iteration:
1. ECC83S first voltage-gain stage.
2. E88CC interstage cathode follower (low-impedance RIAA driver).
3. Passive N1 three-time-constant RIAA network.
4. ECC83S second voltage-gain stage.
5. E88CC final phono cathode-follower buffer.
6. Line-level relay source selector.

Rationale: it uses the already-budgeted E88CC envelope, gives the RIAA network a low and comparatively stable source impedance, and materially reduces response sensitivity to ECC83S plate resistance variation. The cost is higher phono B+ current, an additional active stage, a heater-elevation/grid-bias dependency, and another coupling interface.

Option B remains a proposal. Do not freeze the tube type, operating point, heater reference, B+ rail, component tolerances or RIAA acceptance limit.

## 7. Safety, reliability and verification

- The proposed 180 V plate rail and 79–80 V bias/heater references are hazardous DC domains. No unqualified construction, live probing or servicing is authorized.
- Verify E88CC heater-cathode limits in normal operation, startup, shutdown and single-fault conditions; the shared heater serves both triodes.
- Confirm the 180 V rail remains within the E88CC anode voltage and dissipation limits at high mains/no load.
- Keep the MC/MM input and first ECC83S stage physically separated from rectifier charging loops, mains transformer flux, relays and Bluetooth RF.
- Simulate the complete ECC83S/E88CC stages using sourced tube models and compare model curves to JJ datasheet curves before trusting AC/transient results.
- Run RIAA AC response, source/load sensitivity, tolerance Monte Carlo, overload, noise and ripple simulations.
- Measure RIAA response, noise, hum and overload on a safely constructed prototype under competent supervision.
- A bleeder does not prove stored energy is discharged; require a rated discharge procedure and voltage verification.

No LTspice simulation, physical measurement or qualified safety review has been performed.

## 8. Sources

- JJ Electronic ECC83S datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc83s.pdf
- JJ Electronic E88CC datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf
- Analog Devices, Walt Jung, *Op Amp Applications Handbook*, Section 6-1, Figure 6-9 (passive three-terminal N1/N2 RIAA networks): https://www.analog.com/media/en/training-seminars/design-handbooks/Op-Amp-Applications/Section6.pdf

**Evidence classification:** Tube ratings and typical parameters are sourced manufacturer data. Network responses, gain arithmetic, dissipation and Monte Carlo statistics are analytical calculations for explicit assumptions. No LTspice run, nonlinear tube simulation, physical measurement or gate approval is claimed.
