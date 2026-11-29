# G1 Source and Gain Budget — Engineering Note

**Revision:** 0.6  
**Status:** Analytical working note; proposals only  
**Gate:** G1 system architecture (OPEN)  
**Date:** 2026-11-29

## 1. Objective and affected requirements

Develop a source-level and gain envelope for LINE, MM, MC and representative power-amplifier interfaces. This note supports SYS-001/002, IN-001/002/003/007, OUT-001/002/007/009 and PERF-001/002/003/004/005/006/007/010/011/012/013/014/015. It does not amend the approved requirements or select phono, volume or output circuitry.

## 2. Confirmed inputs and provisional assumptions

### Confirmed

- Line-stage gain shall be selected within 6–12 dB (PERF-011).
- The line-stage maximum-output acceptance point is at least 5 V RMS at 1 kHz into 10 kΩ at no more than 0.1% THD (PERF-005).
- 2 V RMS is the reference output for A-weighted S/N (PERF-006/012); it is not a mandated nominal output for every source.
- LINE input impedance is at least 47 kΩ, with 100 kΩ preferred (IN-007).
- The signal path is stereo and the main audio stages are tube-based.
- MM and MC inputs are required. MM loading and MC loading remain proposed/TBD, not approved.
- Two 6E5 indicators are required; their implementation is a G3 task.

### Provisional comparison cases

- IEC 61938:2018 consumer audio interface reference: 0.5 V rated output, 2 V maximum output, 22 kΩ rated load and source impedance no greater than 2.2 kΩ. This is an interoperability reference, not a universal maximum for modern DACs.
- A 2.0–2.1 V RMS digital source is used as a practical higher-level scenario; the 2.1 V example is the published Audiolab 3000CD figure previously reviewed in G1.
- Cartridge examples are manufacturer-published output voltages at 1 kHz and 5 cm/s: Ortofon 2M Red 5.5 mV; Ortofon MC Quintet Red 0.5 mV; Denon DL-103 0.3 mV.
- A Rotel RB-1552MKII is used as one concrete amplifier interface example: RCA sensitivity 1.5 V with 12 kΩ input; XLR sensitivity 2.5 V with 100 kΩ input. This is an example, not a universal amplifier envelope.
- A provisional **10 dB net line gain** is used for arithmetic only. It is not approved or frozen. “Net” means measured from the selected LINE input connector to the output connector with tone bypass engaged and the volume control at its defined maximum setting; the eventual control/tone implementation may change this definition.

## 3. Equations

Voltage gain:
\[
A_v=10^{G_{dB}/20}
\]

Required gain:
\[
G_{dB}=20\log_{10}(V_{out}/V_{in})
\]

For a phono source:
\[
V_{out}=V_{cartridge}\,A_{phono}\,A_{line}
\]

The calculations below assume unity selector gain, tone DIRECT/bypass, and the provisional maximum-volume factor of unity. Real attenuator insertion loss, loading, RIAA response and output-stage gain must be incorporated in the circuit-level design.

## 4. LINE source scenarios

At 10 dB net line gain, \(A_v=3.162\).

| Source level | Ideal output | Interpretation |
|---:|---:|---|
| 0.50 V RMS | 1.58 V RMS | Near the 1.5 V RCA sensitivity example; below 2.5 V XLR sensitivity example |
| 2.00 V RMS | 6.32 V RMS | Exceeds the 5 V minimum-output target if the stage has the required headroom |
| 2.10 V RMS | 6.64 V RMS | Same conclusion; higher-level source requires usable volume attenuation |

For comparison:
- 6 dB gives 1.995× voltage gain: 0.50 V → 1.00 V; 2.00 V → 3.99 V.
- 10 dB gives 3.162×: 0.50 V → 1.58 V; 2.00 V → 6.32 V.
- 12 dB gives 3.981×: 0.50 V → 1.99 V; 2.00 V → 7.96 V.

The 10 dB candidate is a compromise, not a final answer. It can approximately meet the 1.5 V RCA sensitivity example from a 0.5 V source, but it does not meet the 2.5 V balanced sensitivity example from that source. The 12 dB candidate still produces only 1.99 V from 0.5 V. A lower-sensitivity power amplifier or higher-output source may therefore be needed for full rated power in some combinations; the preamplifier must not be assigned responsibility for every possible amplifier sensitivity.

At the high-source end, 2.0–2.1 V input with 10 dB gain produces 6.32–6.64 V at maximum volume. The output stages must be assessed for clean headroom above the 5 V acceptance point or the volume control must provide predictable attenuation in normal use. The 5 V requirement is a minimum capability, not a maximum output clamp.

## 5. Phono reference gain envelope

Using 2.00 V RMS as a convenient reference output and the provisional 10 dB line gain:

\[
G_{phono}=20\log_{10}(2.00/V_{cartridge})-10\text{ dB}
\]

| Cartridge reference example | Output at 1 kHz, 5 cm/s | Total gain to 2 V | Required phono gain with 10 dB line gain |
|---|---:|---:|---:|
| Ortofon 2M Red (MM) | 5.5 mV | 51.2 dB | 41.2 dB |
| Ortofon MC Quintet Red | 0.5 mV | 72.0 dB | 62.0 dB |
| Denon DL-103 (MC) | 0.3 mV | 76.5 dB | 66.5 dB |

These figures are nominal reference-signal gain arithmetic only. They are not overload or noise design values. Cartridge output varies with groove velocity and recording content; the design must allow peak groove signals above the 5 cm/s reference without clipping, and must calculate equivalent input noise using cartridge source resistance/impedance, input network, tube noise, hum and bandwidth. MM/MC gain selection belongs to G2.

The current G2 MM candidate provides approximately **41.35 dB net phono gain** at 1 kHz, so the 5.5 mV 2M Red reference produces approximately 0.642 V RMS at the phono output and 2.03 V RMS after the provisional +10 dB line stage. This is an analytical candidate, not an approved gain or a measured result. The revised SUT-fed MC output-level cases are in `docs/G2_MC_TOPOLOGY_COMPARISON.md`.

### MC SUT implication (illustrative only)

A 1:10 step-up transformer provides an ideal 20 dB voltage increase before losses and loading. A 0.3 mV cartridge would become 3.0 mV ideally; the remaining gain to 2 V, with a 10 dB line stage, would be about 46.5 dB in the following phono stage. A 0.5 mV cartridge would become 5.0 mV; remaining phono gain would be about 42.0 dB.

This arithmetic does not establish that a 1:10 SUT is suitable. Actual ratio, winding resistance, leakage inductance, magnetizing inductance, parasitic capacitance, cartridge source impedance, load reflected to the cartridge, hum pickup and overload must be evaluated against the selected cartridge family.

## 6. Output load and amplifier compatibility

The approved 10 kΩ performance load is a test condition. It is not yet a confirmed minimum operating load for every real amplifier. The Rotel example's 12 kΩ RCA input is close to the test load, while its 100 kΩ XLR input is substantially lighter. A 10 kΩ test load is therefore a useful conservative resistive design point for the cited examples, but the project still needs an explicit operating-load and cable-capacitance envelope before G4 can close.

The approved output impedance limit is ≤150 Ω from 20 Hz–20 kHz (PERF-007). The XLR implementation must separately define per-leg source impedance and differential output impedance, as well as common-mode and phase symmetry. Do not infer the per-leg XLR limit from the existing wording.

## 7. Recommendation and trade-offs

1. Retain 10 dB as the leading net LINE gain candidate for detailed G3/G4 evaluation; do not approve it yet.
2. Use 0.5 V and 2.0–2.1 V RMS as initial LINE source scenarios, while treating the IEC value as a reference and the higher level as a representative manufacturer example, not a universal bound.
3. For G2, evaluate MM gain around the 41 dB reference case and MC gain around 62–67 dB for the cited low-output cartridges, with explicit peak-overload and noise margins. These are starting calculation points, not circuit targets.
4. Evaluate both active MC gain and SUT + MM-stage approaches; do not select an SUT ratio until cartridge and noise/loading cases are compared.
5. Define the line gain at an unambiguous pair of measurement points and with tone DIRECT engaged. Later quantify tone-network insertion loss in both active and bypass modes.
6. Include the 12 kΩ RCA and 100 kΩ XLR amplifier input examples in output-stage load analysis, alongside the 10 kΩ approved performance test load.

## 8. Safety, reliability and verification

No mains or B+ construction instructions are provided here. Tube-stage operating points, dissipation, startup stress, insulation, heater-to-cathode limits and fault conditions remain subject to the relevant subsystem design and qualified safety review.

Verification plan:
- Independently check all gain conversions and calculations.
- At G2, calculate phono gain, input-referred noise, RIAA response, peak groove overload and cartridge loading for MM and MC.
- At G3, measure/compute volume maximum insertion factor, tracking, attenuation range and tone-network insertion loss.
- At G4, calculate and simulate output swing, THD, output impedance, stability and balanced-leg symmetry for the defined load/cable envelope.
- During final verification, test both channels with documented source impedance, load, analyzer bandwidth, output level and warm-up conditions.

## 9. Limitations and unresolved decisions

- No cartridge population or user cartridge model has been specified; examples are not a compatibility guarantee.
- The IEC 61938 reference does not bound all modern source outputs.
- The line gain is still open within the approved 6–12 dB range.
- Tone insertion loss, volume law and maximum-volume insertion factor remain uncalculated.
- Amplifier sensitivity examples do not define the entire market.
- No tube operating point, topology, component value, SPICE result or physical measurement is established by this note.

## 10. Sources

- IEC 61938:2018, Table 2, consumer audio-only interface: https://standards.iteh.ai/catalog/standards/iec/01bb6b1a-5eb4-45e2-8567-2610c5bd1e75/iec-61938-2018
- Ortofon 2M Red official specifications: https://ortofon.com/products/2m-red
- Ortofon MC Quintet Red official specifications: https://ortofon.com/products/mc-quintet-red
- Denon DL-103 official specifications: https://www.denon.com/en/product/turntable-cartridges/dl-103/DL103.html
- Rotel RB-1552MKII official specifications: https://www.rotel.com/product/rb-1552-mkii
- Audiolab 3000CD published specification (2.1 V RMS) previously reviewed in G1; revalidate exact manual revision before final interface freeze.

**Evidence classification:** All values in Sections 4–5 are analytical calculations from the cited manufacturer/reference values and stated assumptions. No SPICE simulation or physical measurement has been performed.


## 11. Volume-control insertion-loss dependency

The G3 candidate 50 kΩ binary T-pad ladder introduces a fixed 6.02 dB attenuation at its maximum-volume setting: a 50 kΩ source resistor feeding a 50 kΩ terminated ladder/buffer input. The variable ladder then provides 0–63.5 dB additional attenuation. This topology is a proposal only.

If the 10 dB connector-to-connector line gain candidate is retained:
- DIRECT mode requires approximately +22.02 dB active tube gain after the maximum-volume attenuator, with a matched 6 dB reference pad replacing the tone network, before output-stage gain corrections.
- Tone-flat mode, using the provisional 6 dB provisional passive tone-network loss, requires approximately +22.02 dB active tube gain after the maximum-volume attenuator, before output-stage gain corrections.

The 10 dB net gain examples in Section 4 remain valid as connector-to-connector arithmetic; they do not imply that the active tube gain block itself is 10 dB. The final gain must be separately reconciled for RCA and XLR output-stage transfer functions, tone/DIRECT mode, volume network, selector loading and source impedance. If a different volume topology is selected, recalculate these figures.


## 12. High-level source and tone-boost operating envelope

With the provisional 10 dB net line gain at maximum volume:
- A 2.1 V RMS source produces approximately 6.64 V RMS at the output with tone controls flat.
- With approximately +6 dB maximum tone boost, the arithmetic output demand could approach 13.25 V RMS.
- To keep the output at or below 5 V RMS, the volume control would need at least 2.46 dB attenuation with flat tone, or approximately 8.46 dB attenuation at maximum boost.

The relay ladder provides 0.5 dB steps, so these attenuation settings are available. This is not an additional maximum-output requirement: PERF-005 specifies a minimum capability of 5 V RMS at 1 kHz, not a 5 V ceiling. It does identify the need to verify clipping/headroom for high-level sources at high volume and tone boost. The final output stages must be checked at the required 5 V condition and at representative higher-level operating points; the transformer-coupled XLR stage's low-frequency saturation envelope is a separate constraint.


## 13. Candidate line-stage gain distribution

A practical tube allocation for the provisional 10 dB connector-to-connector line gain is one ECC83S per channel after the tone/DIRECT network:
1. First triode: common-cathode voltage-gain stage.
2. Second triode: cathode-follower buffer.
3. A passive output pad sets the net gain presented to the RCA/XLR output stages.

An illustrative first-triode calculation uses the JJ ECC83S typical parameters at 250 V / −2 V / 1.2 mA: \(\mu=100\), \(r_p=62.5\,k\Omega\), \(g_m=1.6\,mS\). With a 100 kΩ anode resistor, 1.5 kΩ unbypassed cathode resistor and approximately 1 MΩ following load, the small-signal gain estimate is:

\[
A_v\approx\frac{\mu R_L}{r_p+R_L+(\mu+1)R_k}
=\frac{100\times90.9k}{62.5k+90.9k+151.5k}
\approx29.8
\]

This is approximately 29.5 dB. At 1.2 mA, the DC cathode voltage is approximately 1.8 V and the plate voltage is approximately 130 V from a 250 V B+ rail; the resulting plate dissipation is approximately 0.15 W. These are first-order calculations from typical datasheet parameters, not a load-line solution.

A second ECC83 section can be configured as a cathode follower at approximately 1.2 mA with a 10 kΩ cathode resistor (about 12 V cathode DC). With the proposed output-pad load, a first-order follower gain is about 0.93 (−0.65 dB), with output impedance on the order of 0.6 kΩ. A coupling capacitor is required to block the cathode DC from the pad/output-stage grid.

A simple series resistor of approximately 59 kΩ feeding a 50 kΩ output-stage input termination gives about 6.8 dB attenuation from the cathode follower (including its approximate source impedance). The resulting line-gain-block net gain is approximately:

\[
29.5-0.65-6.8\approx22.1\,dB
\]

This is close to the required 22.02 dB net line block gain for the 10 dB system target after the 6.02 dB volume ladder and 6 dB tone-flat loss. The direct path uses a matched 6 dB reference pad in place of the tone network, leaving the tube gain unchanged.

The refined RCA ECC99 loaded cathode-follower estimate is approximately −0.62 dB, giving about +9.38 dB connector gain from the +10 dB common line block. The LL1970/E88CC XLR stage has a first-order open-loop differential gain estimate of +15.4 dB. A simplified tertiary-feedback screen gives +3.5 to +7.5 dB closed-loop gain, with an estimated 64–102 Ω differential output impedance; a mode-specific input pad of approximately −3.5 to −7.5 dB would bring the complete XLR output stage near unity gain. The feedback factor and pad are not selected; winding polarity, feedback topology, loop stability and actual tube operating point remain to be verified in G4.

This is a candidate gain distribution only. Verify the actual ECC83S DC operating points, cathode-follower gain/source impedance, coupling-capacitor response, output-pad loading, tube spread and overload recovery in the complete schematic and SPICE model.


## 14. Output-stage gain correction — current integrated candidate

The G4 output-stage analysis now provides a first-order gain estimate for each dedicated output path:

| Output mode | Output-stage candidate | Output-stage gain correction | System connector gain with +10 dB common line block |
|---|---|---:|---:|
| RCA | ECC99 cathode follower | −0.62 dB | +9.38 dB |
| XLR | E88CC push-pull / LL1970 with tertiary feedback | +3.5 to +7.5 dB closed-loop, plus −3.5 to −7.5 dB mode-specific input pad | approximately +10 dB |

The XLR estimate uses a 5.5:1 transformer ratio, a 10 kΩ differential load and a simplified feedback factor of 0.25–0.5. It is an analytical screen only. The output stage must be modeled with the actual transformer winding connections, tube bias, feedback network and load before the pad is selected.

This is preferable to assuming that the XLR transformer stage is unity gain open-loop. The common line-stage gain can remain the same for both output modes while the XLR input pad compensates the transformer driver's closed-loop gain. The output-mode relay can select the appropriate path and pad together. No new approved requirement or output topology decision is created by this proposal.
