# G1 Candidate Tube Complement and Preliminary Power Envelope

**Revision:** 0.7  
**Status:** Candidate architecture for analysis only; no tube type or operating point approved  
**Gate:** G1 system architecture / G5 power sizing dependency  
**Date:** 2026-11-29

## 1. Objective

Develop a coherent candidate tube-function allocation and preliminary heater/B+ load envelope so the system architecture and rectifier shortlist can be evaluated quantitatively. This is not a circuit design, BOM or approved tube selection.

## 2. Candidate system architecture used for this estimate

This candidate combines the current preliminary recommendations:
- MM phono: two ECC83S voltage-gain stages per channel, a low-impedance passive N1 RIAA network driven by an E88CC interstage cathode follower, and the second E88CC triode as the final phono buffer.
- Volume: 50 kΩ matched T-pad relay ladder, terminated by a dedicated tube buffer before the passive tone network.
- MC phono: one dual-ratio 1:16 / 1:32 SUT per channel feeding the MM/RIAA stage (G2 proposal).
- LINE/tone: common volume control, passive tone network, tube gain-recovery stage; DIRECT mode switches to the lower tube gain condition so output level remains matched.
- RCA: dedicated single-ended tube output buffer.
- XLR: push-pull tube driver plus balanced output transformer (Lundahl LL1970 is a candidate).
- Two 6E5 indicators, one per channel.
- One tube rectifier for B+, with separate filtered phono, line/output and indicator branches as the starting PSU architecture.

All of the above are proposals from preliminary engineering notes, not approved decisions.

## 3. Candidate tube allocation

| Function | Candidate tube | Quantity | Candidate use |
|---|---|---:|---|
| MM phono gain | JJ ECC83S | 2 | One dual-triode per channel; two gain sections with buffered low-impedance N1 passive RIAA between them |
| Phono interstage/RIAA and output buffers | JJ E88CC | 2 | Both triodes per tube used: one interstage cathode follower drives the low-impedance N1 RIAA network; the second triode is the final phono output buffer |
| Volume-control output buffer | JJ E88CC | 2 | One tube per channel; 50 kΩ attenuator termination and low-impedance drive to passive tone network |
| Line/tone gain recovery | JJ ECC83S | 2 | One dual-triode per channel; common-cathode gain stage plus cathode follower, with a matched 6 dB reference pad in DIRECT |
| RCA output buffer | JJ ECC99 | 2 | One tube per channel; single-ended tube buffer |
| XLR output driver | JJ E88CC | 2 | One dual-triode per channel in push-pull transformer drive; LL1970 candidate |
| Level indicators | RCA 6E5 | 2 | One per channel |
| B+ rectifier | JJ EZ81 or GZ34S | 1 | EZ81 lower-current candidate; GZ34S higher-current alternative |
| Optional 6E5 target regulator | 0D3 / VR150 | 1 | Cold-cathode 150 V regulator; no heater; optional depending on main B+ range |
| MC step-up | Lundahl LL1941 | 2 | One transformer per channel; 1:16 / 1:32 ratio selection |
| XLR output transformer | Lundahl LL1970 | 2 | One transformer per channel; push-pull ECC88 drive |

This allocation does not include a separate active MC head amplifier, separate phono rectifier or standby tube; any additional gain/buffer section would increase the tube and power budget. The optional 0D3 regulator is not included in the 15-tube base count.

## 4. Heater current budget

Manufacturer datasheet heater ratings used:
- JJ ECC83S: 6.3 V, 0.30 A per tube.
- JJ E88CC: 6.3 V, 0.30 A per tube.
- JJ ECC99: 6.3 V, 0.80 A per tube.
- RCA 6E5: 6.3 V, 0.30 A per tube.
- JJ EZ81: 6.3 V, 1.00 A per tube.

| Tube family | Qty | Heater current each | Total heater current | Nominal heater VA |
|---|---:|---:|---:|---:|
| ECC83S | 4 | 0.30 A | 1.20 A | 7.56 VA |
| E88CC | 6 | 0.30 A | 1.80 A | 11.34 VA |
| ECC99 | 2 | 0.80 A | 1.60 A | 10.08 VA |
| 6E5 | 2 | 0.30 A | 0.60 A | 3.78 VA |
| **Audio + indicators subtotal** | **14** | — | **5.20 A** | **32.76 VA** |
| EZ81 rectifier | 1 | 1.00 A | 1.00 A | 6.30 VA |
| **Total across isolated heater winding(s)** | **15** | — | **6.20 A** | **39.06 VA** |

This is a nominal heater load sum only. It is not a transformer rating. Winding partition and heater reference are not selected:
- EZ81 requires a separate heater winding because its cathode is at B+ potential; do not casually share its heater with low-voltage audio heaters.
- E88CC buffer cathode elevation and heater-cathode limits may require a dedicated elevated heater reference/winding.
- ECC99 output follower heater-cathode limits must be checked at the actual cathode DC voltage.
- 6E5 heater reference must keep its heater-cathode potential within the selected tube datasheet limit (90 V maximum in the cited 1944 RCA data).
- AC versus DC heating and heater elevation remain open; see G5 heater analysis to follow.

## 5. Illustrative B+ current envelope

The following currents are explicit design assumptions for load-envelope screening, not selected operating points. They must be replaced by tube load-line calculations and actual circuits.

| Function | Assumed current basis | Stereo B+ current |
|---|---|---:|
| ECC83S MM + line stages | 4 tubes × 2 sections × 1.2 mA/section | 9.6 mA |
| E88CC phono buffers | 2 tubes × 2 active sections × 12 mA (candidate) | 48 mA |
| E88CC volume buffers | 2 tubes × 1 active section × 8–12 mA | 16–24 mA |
| ECC99 RCA buffers | 2 tubes × 1 active section × 18 mA | 36 mA |
| E88CC XLR push-pull drivers | 2 tubes × 2 sections × 5–13 mA/section | 20–52 mA |
| 6E5 target + triode plates | 2 tubes, conservative published typical planning case | 9.38–9.48 mA |
| **Preliminary total** | — | **139.0–179.1 mA** |

A simple single-rail equivalent at 245 V is 34.1–43.9 W DC, but this is **not the actual total DC power**: the phono E88CC candidate uses a 180 V rail, the XLR transformer driver uses a 270 V center-tap rail, and the volume/RCA rails are not yet fixed. The actual DC power must be calculated as the sum of each rail voltage × its load current, plus dropping-resistor and regulator losses. The current sum remains useful only as an early rectifier/rail-current screen when the branch topology is known. This is a calculated DC load estimate only; it is not transformer VA, rectifier input power or a complete PSU rating.

### Rectifier screening implication

JJ's EZ81 datasheet gives capacitor-input examples of:
- 160 mA DC at 2×250 V AC, 50 µF reservoir, 2×150 Ω effective series resistance, 245 V DC output;
- 150 mA at 2×350 V AC, 50 µF, 2×230 Ω, 352 V DC.

The revised 139–179 mA load fits below the 150–160 mA EZ81 examples only at the lower end and exceeds both at the upper end; no robust margin is demonstrated. Carry the GZ34S as the leading rectifier candidate. The GZ34S 250 mA examples offer more current headroom, subject to the actual transformer/filter conditions. The selected transformer voltage, winding resistance, first capacitor, effective series resistance, mains frequency, load regulation and no-load B+ must be checked. The target supply for the 6E5s must not exceed the actual tube's maximum rating under high-mains/no-load conditions.

The GZ34S remains the alternative if the final operating points raise total B+ current or if the required rail voltage/filter topology cannot be supported by the EZ81 within its datasheet conditions.

## 6. Operating-point constraints that can change the estimate

1. **ECC83S:** the typical 1.2 mA point is a gain-stage reference only. Gain, noise, plate voltage, plate resistor and RIAA loading must be calculated.
2. **E88CC:** 15 mA at 90 V is the datasheet typical point, but it is not automatically suitable for a cathode follower at a high B+ rail. Plate dissipation is limited to 1.5 W per triode, cathode current to 20 mA and heater-cathode voltage is polarity-dependent (120 V / 60 V in the JJ data). The 12 mA per-section phono-buffer current is a candidate assumption for both E88CC triodes per channel; the 8–12 mA volume-buffer current remains an exploratory assumption for one active section per tube. The 5–13 mA/section XLR driver range is also exploratory. For the E88CC XLR driver, the actual anode-to-cathode voltage must be kept within its 220 V limit and plate dissipation within 1.5 W; at 7 mA, anode-to-cathode voltage must be no more than about 214 V to stay below 1.5 W.
3. **ECC99:** typical 150 V / 18 mA / 9.5 mA/V, with 3.5 W plate dissipation per triode and 200 V heater-cathode limit. A 150 V anode-to-cathode drop at 18 mA corresponds to 2.7 W, below the 3.5 W limit; actual follower bias and dissipation must be calculated from the final circuit.
4. **6E5:** target current differs among RCA data revisions; 4.5 mA per tube is a conservative published typical planning value, not a guaranteed maximum.
5. **Output mode:** both RCA and XLR output stages are assumed to remain powered even though only one output mode is selected. This avoids warm-up delay and mode-dependent tube aging; if a power-down scheme is later considered, startup and mute behavior must be reviewed.
6. **No load margin has been added.** Tube variation, ageing, mains tolerance, component tolerances and startup current are not included in the B+ range.

## 7. Preliminary architecture recommendation

Carry this candidate complement forward for detailed circuit analysis because it is internally coherent with:
- tube-only active audio output stages;
- a dedicated RCA tube buffer;
- a true-balanced XLR transformer secondary driven by a tube push-pull stage;
- passive split-RIAA MM phono;
- SUT-based MC gain;
- two 6E5 channel indicators;
- a single tube B+ rectifier and separate downstream filter branches.

The preliminary heater sum remains approximately 39.1 VA with EZ81 (42.3 VA with GZ34S) across the required isolated heater winding(s). The revised base B+ current estimate is 139–179 mA, excluding the optional 0D3/VR150 target-regulator branch. This makes the GZ34S the leading rectifier candidate; EZ81 is not supported across the full estimated load range. For an optional 0D3/VR150 branch using a provisional 6.0 kΩ series resistor and 240–350 V upstream B+, branch current is 15.0–33.3 mA. Replacing the earlier 9.4 mA 6E5 planning load with that branch current gives a screening total of approximately 145–203 mA. This is not a transformer rating; the actual 6E5 load at 150 V, regulator current, startup and resistor-string thermal/voltage ratings must be checked. These values are early screening estimates, not a completed power budget.

**Do not approve or freeze this tube complement.** The active XLR alternative, actual RCA buffer, phono output buffer, tube operating points, B+ voltage, heater references, tone-network gain recovery and indicator supply still require analysis.

## 8. Required next calculations

- Calculate tube load lines and dissipation for every triode section.
- Verify E88CC/ECC99 heater-cathode potentials and separate heater references.
- Calculate the actual gain and headroom of MM/RIAA, line/tone and output stages.
- Reconcile output transformer drive requirements with ECC88/ECC99 operating limits.
- Calculate target supply regulation and maximum 6E5 target voltage at no load/high mains.
- Recalculate total B+ current with both output stages powered.
- Calculate heater winding partition, RMS current, voltage regulation and transformer temperature.
- Compare EZ81 and GZ34 rectifier/filter conditions using the actual transformer secondary and first capacitor.
- Calculate transformer VA from rectifier waveform and winding RMS current, not from DC output current alone.

No schematic, SPICE simulation, physical measurement or safety review has been completed.

## 9. Sources

- JJ ECC83S datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc83s.pdf
- JJ E88CC datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf
- JJ ECC99 datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc99.pdf
- JJ EZ81 datasheet: https://www.jj-electronic.com/images/stories/product/rectifying_tubes/pdf/ez81.pdf
- JJ rectifier family datasheets: https://www.jj-electronic.com/en/rectifying-tubes
- RCA 6E5 sheet, 1944: https://rtellason.com/tubedata/6E5.PDF
- RCA RC-17 (1954) 6E5 data: https://www.scribd.com/document/1036578977/RCA-Receiving-Tube-Manual-RC-17-1954
- Lundahl LL1941 MC input transformer: https://www.lundahltransformers.com/wp-content/uploads/datasheets/1941.pdf
- Lundahl LL1970 tube line-output transformer: https://www.lundahltransformers.com/wp-content/uploads/datasheets/1970.pdf

**Evidence classification:** Heater figures and tube limits are sourced manufacturer data. Heater totals, B+ currents and DC power are analytical calculations from explicitly stated assumptions. Candidate topology and operating currents are engineering proposals only.


## 9. Power and thermal implications of the revised high-current scenario

The revised base B+ load is approximately 139–179 mA, excluding the optional 0D3/VR150 branch. At a nominal 245 V this corresponds to approximately 34.1–43.9 W DC. These are endpoint planning values, not transformer VA or a complete worst-case combination.

For the optional 0D3 branch, the current G5 comparison uses a provisional 6.0 kΩ series resistor and 240–350 V upstream B+. The branch current is 15.0–33.3 mA, with 1.35–6.67 W dissipated in the series resistor. Replacing the earlier 9.4 mA unregulated 6E5 planning allowance with this branch current gives a screening total of approximately 145–203 mA. The 0D3 current is the branch current minus the actual 6E5 target/plate load at 150 V; the Tung-Sol data specify 5–40 mA continuous current and at least 185 V DC anode supply to ensure starting. The 6E5 load at 150 V, regulator dissipation, resistor-string voltage rating/thermal derating, startup and fault behavior remain to be calculated.

The GZ34S heater adds 9.5 VA, bringing the candidate heater total to approximately 42.3 VA. The complete mains transformer rating must additionally include rectifier/filter waveform RMS current, B+ winding regulation, control/Bluetooth supplies, startup, temperature rise and required isolation. No transformer VA selection is made here.

No LTspice simulation, physical measurement or qualified safety review has been performed for this preliminary power envelope.
