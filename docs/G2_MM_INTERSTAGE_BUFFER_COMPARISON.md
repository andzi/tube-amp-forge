# G2 MM Phono — Interstage Buffer and RIAA Drive Comparison

**Revision:** 0.3  
**Status:** Engineering proposal; no topology or operating point approved  
**Gate:** G2 phono  
**Date:** 2026-11-29

## 1. Objective

Determine whether the MM input gain stage should drive the passive RIAA network directly or through an E88CC cathode follower. The key issue is the RIAA network's sensitivity to the preceding stage's source impedance and tube variation. The integrated candidate now uses an E88CC input gain triode, its second triode as the RIAA follower, and an ECC83S post-RIAA gain/output stage.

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

## 5. Integrated gain and power consequences

For the representative Ortofon 2M Red (5.5 mV at 1 kHz), the provisional 10 dB net line-stage gain and 2.00 V system reference require approximately 41.2 dB net phono gain. The integrated candidate in `docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md` provides:

| Block | 1 kHz gain |
|---|---:|
| E88CC input gain stage | +25.62 dB |
| E88CC interstage cathode follower | −0.42 dB |
| Buffered N1 RIAA network | −20.15 dB |
| ECC83S post-RIAA gain stage | +36.54 dB |
| ECC83S final cathode follower | −0.24 dB |
| **Net MM phono gain** | **+41.35 dB** |

This predicts approximately 0.642 V RMS at the phono output from 5.5 mV RMS, or approximately 2.03 V RMS after the provisional +10 dB line stage.

The proposed per-channel DC currents are:
- E88CC input gain triode: approximately 1.65 mA.
- E88CC RIAA follower: approximately 12.01 mA.
- ECC83S post-RIAA gain triode: approximately 0.70 mA.
- ECC83S final follower: approximately 2.01 mA.

Total phono B+ current is therefore approximately **32.73 mA stereo**, not the earlier 48 mA estimate that assumed both E88CC sections operated at 12 mA. The tube count and heater load remain one E88CC and one ECC83S per channel, or 1.20 A at 6.3 V for the stereo MM stage.

With the revised tube complement and other candidate loads unchanged, the preliminary total B+ current is approximately **119–159 mA** before the optional 0D3/VR150 target-regulator branch. With that branch, the screening estimate becomes approximately **126–189 mA**. A 245 V single-rail equivalent is approximately 29.1–39.0 W DC, but this is not actual total B+ power because the candidate phono and XLR stages use different rails. Calculate actual power by rail, including dropper and filter losses. This is not transformer VA or a rectifier pass result.

### Input-capacitance consequence

A 35 dB ECC83S common-cathode input stage would have approximately 141 pF Miller capacitance before socket/wiring capacitance, exceeding the proposed 100 pF preamplifier input load. The E88CC input stage at 25.6 dB gives approximately 50 pF Miller capacitance using the third-party model parameters. The preamplifier's total input capacitance should remain at or below 100 pF at the connector; external tonearm/interconnect capacitance is additional. The 100 pF figure must not be interpreted as total cartridge capacitance.

## 6. Recommendation

Carry the following integrated MM/RIAA architecture as the preferred proposal:
1. E88CC first triode: common-cathode MM input gain stage.
2. E88CC second triode: cathode follower driving the low-impedance passive N1 RIAA network.
3. ECC83S first triode: post-RIAA voltage-gain stage.
4. ECC83S second triode: final phono cathode follower.
5. Line-level relay source selector.

Rationale: the E88CC input stage reduces Miller capacitance compared with a high-gain ECC83S input stage; the E88CC follower provides the RIAA network with a low and comparatively stable source impedance; the ECC83S post-RIAA stage provides the remaining gain and low-impedance output. This reassigns the already budgeted one-E88CC/one-ECC83S-per-channel complement rather than adding tubes.

The direct-plate N1 alternative remains a comparison only. Its existing values were synthesized for an ECC83S source-impedance assumption and must be re-synthesized for the present E88CC input-stage source impedance before a fair comparison.

This is still a proposal. Do not freeze tube types, operating points, heater reference, B+ rails, component tolerances or RIAA acceptance limits.

## 7. Safety, reliability and verification

- The proposed 250 V and 180 V plate rails and 80 V bias/heater reference are hazardous DC domains. No unqualified construction, live probing or servicing is authorized.
- Verify E88CC and ECC83S heater-cathode limits in normal operation, startup, shutdown and single-fault conditions; the shared 80 V heater reference serves triodes at substantially different cathode potentials.
- Confirm the 180 V E88CC follower rail and 250 V gain rails remain within anode-voltage and dissipation limits at high mains/no load.
- Keep the MC/MM input and first ECC83S stage physically separated from rectifier charging loops, mains transformer flux, relays and Bluetooth RF.
- Simulate the complete E88CC/ECC83S stages using the curated Koren models and compare model curves to JJ datasheet curves before trusting AC/transient results. The E88CC model shows a material typical-point mismatch and is not yet validated.
- Run RIAA AC response, source/load sensitivity, tolerance Monte Carlo, overload, noise and ripple simulations.
- Measure RIAA response, noise, hum and overload on a safely constructed prototype under competent supervision.
- A bleeder does not prove stored energy is discharged; require a rated discharge procedure and voltage verification.

No LTspice simulation, physical measurement or qualified safety review has been performed.

## 8. Sources

- JJ Electronic ECC83S datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc83s.pdf
- JJ Electronic E88CC datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf
- Analog Devices, Walt Jung, *Op Amp Applications Handbook*, Section 6-1, Figure 6-9 (passive three-terminal N1/N2 RIAA networks): https://www.analog.com/media/en/training-seminars/design-handbooks/Op-Amp-Applications/Section6.pdf
- Koren tube model library (CC0, third-party JJ parameter fits): https://github.com/smalcolmbrown/Koren_Tubes

**Evidence classification:** Tube ratings and typical parameters are sourced manufacturer data. Network responses, gain arithmetic, dissipation and Monte Carlo statistics are analytical calculations for explicit assumptions. No LTspice run, nonlinear tube simulation, physical measurement or gate approval is claimed.
