# G2 MM Phono — Interstage Buffer and RIAA Drive Comparison

**Revision:** 0.5  
**Updated:** 2026-11-30T22:29:22+02:00 (Europe/Vilnius)  
**Status:** Engineering proposal; no topology or operating point approved  
**Gate:** G2 phono  
**Date:** 2026-11-29T23:49:24+02:00 (initial Git commit)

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

## 3. Option A — Legacy ECC83S direct-plate drive comparison

This historical comparator used a 100 kΩ ECC83S plate resistor and a first-order source resistance of 38.5 kΩ (100 kΩ || 62.5 kΩ). It is not the current tube assignment; the present candidate uses an E88CC input gain stage whose small-signal plate source resistance is estimated at approximately 35.1 kΩ. Re-synthesize the direct-drive alternative for this E88CC source impedance before comparing it fairly. With a 5 pF plate-node capacitance assumption, 22 µF input coupling, 1 MΩ || 100 pF following grid, and 2.2 µF output coupling, the re-synthesized N1 network is:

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

## 4. Option B — E88CC input gain and interstage follower driving a low-impedance N1 network

Use the first E88CC triode as the MM input common-cathode gain stage and the second E88CC triode as the cathode follower driving the RIAA network. After the RIAA network, use the two ECC83S triodes as the post-RIAA voltage-gain stage and final phono output cathode follower. This retains one E88CC and one ECC83S per channel.

The low-impedance RIAA source model is:
- E88CC cathode-follower unloaded output resistance: approximately 86.14 Ω at the candidate 12 mA Koren-model operating point, using 1/(gm + 1/rp + 1/Rk) with the plate treated as AC ground. The standalone N1 Monte Carlo now uses 86.1377 Ω as its nominal source model, derived from the candidate Koren operating point; ±25% is retained as an explicit engineering uncertainty envelope.
- Source-node capacitance: 10 pF first-order assumption for the linear network model.
- Input coupling: 22 µF.
- Following grid: 1 MΩ || 170 pF nominal lumped total. This is close to the 165.763 pF third-party Koren Miller estimate; JJ typical capacitances give 117.786 pF intrinsic Miller capacitance at the same gain, leaving 52.214 pF as an unverified socket/layout allowance. See `docs/G2_ECC83S_POST_RIAA_INPUT_CAPACITANCE_BUDGET_REV0_1.md`. This is not the MM input capacitance.
- Output coupling: 2.2 µF.

Re-synthesized N1 values:

| Component | Value |
|---|---:|
| R1 | 10.2 kΩ |
| R2 | 806 Ω |
| C1 | 293 nF |
| C2 | 100 nF |

Analytical nominal result with the estimated 170 pF ECC83S grid capacitance:
- 1 kHz absolute insertion loss: **20.1485 dB**.
- Maximum normalized error from 10 Hz–50 kHz: **0.0343 dB**.

This is close to the Analog Devices N1 reference network (Figure 6-9) but re-synthesized for the stated source/load and coupling-capacitor model. It is not a direct copy of the reference values.

### Tolerance study

The reproducible analysis in `analysis/riaa/buffered_n1_ac_monte_carlo.py` runs 5,000 independent/uniform trials. It varies:
- RIAA R1/R2 and C1/C2 by the specified tolerance scenario;
- source resistance 86.1377 Ω ±25%;
- source capacitance 10 pF ±5 pF;
- 22 µF and 2.2 µF coupling capacitors ±5%;
- 1 MΩ grid return ±1%;
- Total post-RIAA grid capacitance uniformly 117.386–204 pF by assumption: JJ-typical Miller estimate at the lower end; 170 pF nominal plus the former +20% upper sensitivity bound. The implied parasitic interval is not measured.

| RIAA R/C tolerance | P50 worst error | P90 | P95 | P99 | P99.9 | Maximum |
|---|---:|---:|---:|---:|---:|---:|
| 0.1% R / 0.1% C | 0.0342 dB | 0.0483 dB | 0.0520 dB | 0.0576 dB | 0.0625 dB | 0.0658 dB |
| 0.1% R / 1% C | 0.0509 dB | 0.0788 dB | 0.0853 dB | 0.0957 dB | 0.1037 dB | 0.1075 dB |
| 1% R / 1% C | 0.0664 dB | 0.1141 dB | 0.1274 dB | 0.1498 dB | 0.1746 dB | 0.1862 dB |

This study indicates that the low-impedance drive substantially reduces sensitivity to source-impedance variation. If a future engineering target of ±0.1 dB is adopted, 0.1% resistors and 0.1% matched/selected capacitors are the safer starting point; 1% capacitors are borderline in this model. No RIAA error limit has yet been approved, so these results do not constitute a requirement pass.

### Candidate tube operating points

The integrated candidate operating points are in `docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md`. Key values:
- E88CC input triode: 250 V B+, 100 kΩ plate resistor, 1.5 kΩ unbypassed cathode; approximately 1.65 mA and 25.6 dB gain.
- E88CC RIAA follower: 180 V plate, 80 V grid reference, 6.8 kΩ cathode resistor; approximately 12.0 mA, 81.65 V cathode and 86.14 Ω unloaded output resistance (ideal AC-grounded plate).
- ECC83S post-RIAA gain triode: 250 V B+, 180 kΩ plate resistor, 1.5 kΩ cathode with 470 µF bypass; approximately 36.5 dB gain.
- ECC83S final follower: 250 V plate, 80 V grid reference, 40.2 kΩ cathode resistor; approximately 2.0 mA and 500 Ω output resistance.

The third-party E88CC Koren model has a material mismatch against the JJ typical plate-resistance point. These operating points are analytical model estimates, not load-line verification or measured tube data.


## 5. Integrated gain and power consequences

For the representative Ortofon 2M Red (5.5 mV at 1 kHz), the provisional 10 dB net line-stage gain and 2.00 V system reference require approximately 41.2 dB net phono gain. The integrated candidate in `docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md` provides:

| Block | 1 kHz gain |
|---|---:|
| E88CC input gain stage | +25.62 dB |
| E88CC interstage cathode follower | −0.42 dB |
| Buffered N1 RIAA network, loaded-node-to-grid transfer | −20.080 dB |
| ECC83S post-RIAA gain stage | +36.54 dB |
| ECC83S final cathode follower | −0.24 dB |
| **Net MM phono gain** | **+41.41 dB** |

This predicts approximately 0.647 V RMS at the phono output from 5.5 mV RMS, or approximately 2.05 V RMS after the provisional +10 dB line stage.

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

- The proposed 250 V and 180 V plate rails, +40 V phono heater elevation and separate +80 V follower grid-bias reference are hazardous DC domains. No unqualified construction, live probing or servicing is authorized.
- Verify E88CC and ECC83S heater-cathode limits in normal operation, startup, shutdown and single-fault conditions. The former 80 V heater elevation violated the E88CC input triode's −60 V limit; the revised +40 V heater elevation is separate from the +80 V follower grid-bias reference.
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


## 9. Heater-cathode rating correction — 2026-11-30T21:10:00+02:00

The previous +80 V heater elevation is withdrawn. With E88CC input cathode ≈2.45 V, it would create Vk−Vh≈−77.55 V, exceeding JJ's negative 60 V heater-cathode limit. Carry +40 V as the revised heater-elevation candidate; keep the +80 V follower grid references separate. Nominal static and center-referenced heater-waveform checks are documented in `docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md` revision 0.4. No startup/shutdown, reference-loss, heater-fault or single-fault verification is claimed.


## 10. Integrated gain reference-plane correction — 2026-11-30

The standalone N1 network result uses an 86.14 Ω Thevenin source derived from the candidate Q2 Koren point. The earlier integrated gain budget also used an E88CC follower gain already calculated into the RIAA input impedance, thereby counting the follower's output resistance twice.

For the integrated cascade, use the loaded follower gain (−0.425 dB) followed by the network transfer from the actual loaded follower-output node to the ECC83S grid (−20.080 dB). The standalone 20.152 dB source-referenced network result and its 5,000-trial source-impedance tolerance study remain valid in their stated reference plane; they are not the correct factor to multiply after the already-loaded follower gain.

Corrected total MM gain is +41.412 dB (41.41 dB rounded), giving approximately 0.647 V RMS from 5.5 mV RMS at 1 kHz. This is a calculation-reference correction only; no circuit values or requirements are approved.


## ECC83S Miller-capacitance arithmetic correction — 2026-12-01

The JJ-typical first-order Miller estimate was previously entered as 117.786 pF; the multiplication was 0.400 pF too high. Correct arithmetic is 1.6 + 1.7 × (1 + 67.1094) = 117.386 pF. The standalone N1 Monte Carlo lower endpoint is corrected to 117.386 pF, and the 0–86.614 pF additional-parasitic envelope is the corrected 204 pF upper endpoint. The recalculated Monte Carlo values are in the independent RIAA audit; the rounded table above is updated where the displayed precision changes. No nominal 170 pF response or integrated MM gain changes.
