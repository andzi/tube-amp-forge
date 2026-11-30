# G1 Source and Gain Budget — Engineering Note

**Revision:** 0.18  
**Status:** Historical source/gain scenarios with current D-026 conditional source-to-output calculations; no connector gain verified  
**Gate:** G1 system architecture (OPEN)  
**Date:** 2026-11-30T20:48:00+02:00 (revision 0.18)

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

The simple source/cartridge arithmetic below uses unity selector gain and an idealized unity maximum-volume factor only as a comparison reference. The integrated candidate is different: its 50 kΩ T-pad has approximately 6.02 dB insertion loss at maximum setting, and the current connector-gain estimates include that loss, the approximately 6 dB flat tone-network loss (or matched DIRECT reference pad), and the proposed RCA/XLR output-stage corrections. Do not combine the unity-factor arithmetic with the integrated connector-gain figures. See `docs/G1_INTEGRATED_LINE_STAGE_AND_POWER_RECONCILIATION.md` for the reconciled candidate calculation.

## 4. LINE source scenarios

For ideal 10 dB net line gain, \(A_v=3.162\). The current integrated candidate is approximately +9.36 dB RCA and +9.98 dB XLR at the connectors.

| LINE input | RCA output (+9.36 dB) | XLR output (+9.98 dB) |
|---:|---:|---:|
| 0.50 V RMS | 1.47 V RMS | 1.58 V RMS |
| 2.00 V RMS | 5.88 V RMS | 6.32 V RMS |
| 2.10 V RMS | 6.17 V RMS | 6.64 V RMS |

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

The current G2 MM candidate provides approximately **41.35 dB net phono gain** at 1 kHz, so the 5.5 mV 2M Red reference produces approximately 0.642 V RMS at the phono output. With the current line-stage/output-stage candidates, the expected connector levels are approximately **1.89 V RMS RCA** and **2.03 V RMS XLR**. These are analytical candidates, not approved gains or measured results. The revised SUT-fed MC output-level cases are in `docs/G2_MC_TOPOLOGY_COMPARISON.md`.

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
- Preliminary MM and line-stage operating points and LTspice-compatible netlists now exist in the repository, but no SPICE simulation or physical measurement has been performed. All component values and topologies remain proposals.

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

With the current connector-gain candidates at maximum volume:
- A 2.1 V RMS source produces approximately 6.17 V RMS RCA and 6.64 V RMS XLR with tone controls flat.
- With approximately +6 dB maximum tone boost, the arithmetic output demand could approach 12.3 V RMS RCA and 13.25 V RMS XLR.
- To keep the output at or below 5 V RMS, the volume control would need at least approximately 1.83 dB RCA / 2.46 dB XLR attenuation with flat tone, or 7.83 dB RCA / 8.46 dB XLR attenuation at maximum boost.

The relay ladder provides 0.5 dB steps, so these attenuation settings are available. This is not an additional maximum-output requirement: PERF-005 specifies a minimum capability of 5 V RMS at 1 kHz, not a 5 V ceiling. It does identify the need to verify clipping/headroom for high-level sources at high volume and tone boost. The final output stages must be checked at the required 5 V condition and at representative higher-level operating points; the transformer-coupled XLR stage's low-frequency saturation envelope is a separate constraint.


## 13. Candidate line-stage gain distribution

The current detailed candidate is documented in `docs/G1_LINE_STAGE_OPERATING_POINT_PRELIMINARY.md` and `simulation/line_stage/ecc83_line_stage_candidate.cir`. It uses one JJ ECC83S per channel:
1. First triode: common-cathode voltage-gain stage, 250 V B+, 47 kΩ plate resistor and 2.26 kΩ unbypassed cathode resistor.
2. Second triode: cathode follower, 250 V plate, 80 V grid reference and 40.2 kΩ cathode resistor.
3. The follower drives the selected dedicated RCA or XLR tube output stage. A 50 kΩ load is used as a conservative stress case; G4 proposes 1 MΩ nominal and ≥100 kΩ minimum input impedance, subject to the actual topology.

Koren-model analytical estimates:
- Gain-stage current 0.829 mA; plate 211.05 V; cathode 1.873 V; plate dissipation 0.173 W.
- Gain-stage voltage gain +22.274 dB into 1 MΩ; estimated Miller input capacitance 35.9 pF.
- Follower current 2.009 mA; cathode 80.765 V; plate dissipation 0.340 W; output resistance approximately 500 Ω.
- Follower gain −0.279 dB into the 50 kΩ stress load.
- Combined active line block: approximately **+21.995 dB**.

The 50 kΩ volume T-pad has 6.02 dB maximum-setting insertion loss. The passive tone network has approximately 6 dB flat insertion loss. Therefore the gain before the dedicated output stage is approximately:

\[
21.995-6.02-6.00=+9.975\,dB
\]

Applying the current output-stage corrections:
- RCA ECC99 output stage: approximately −0.62 dB, giving approximately **+9.36 dB RCA connector gain**.
- XLR E88CC/LL1970 stage: proposed feedback gain and mode-specific input pad give approximately 0 dB net output-stage correction, giving approximately **+9.98 dB XLR connector gain**.

The 35.9 pF line-stage input capacitance appears in parallel with the 1 MΩ grid return. This makes the passive tone-network load frequency-dependent and must be included in the G3 response simulation; see `docs/G3_PASSIVE_TONE_CONTROL_ANALYSIS.md`. The current model predicts the effective load approaches 81 kΩ at 50 kHz, which is an open PERF-001 integration risk.

The preliminary line-stage B+ current is approximately 2.84 mA per channel (5.68 mA stereo); heater load is 0.60 A at 6.3 V (3.78 VA stereo). These are analytical estimates, not measured values. The output-stage input impedance, actual tone network, DIRECT reference pad, tube spread and complete loaded gain must be verified before selecting component values.

## 14. Output-stage gain correction — current integrated candidate

The G4 output-stage analysis now provides a first-order gain estimate for each dedicated output path:

| Output mode | Output-stage candidate | Output-stage gain correction | System connector gain with +10 dB common line block |
|---|---|---:|---:|
| RCA | ECC99 cathode follower | −0.62 dB | +9.38 dB |
| XLR | E88CC push-pull / LL1970 with tertiary feedback | +3.5 to +7.5 dB closed-loop, plus −3.5 to −7.5 dB mode-specific input pad | approximately +10 dB |

The XLR estimate uses a 5.5:1 transformer ratio, a 10 kΩ differential load and a simplified feedback factor of 0.25–0.5. It is an analytical screen only. The output stage must be modeled with the actual transformer winding connections, tube bias, feedback network and load before the pad is selected.

This is preferable to assuming that the XLR transformer stage is unity gain open-loop. The common line-stage gain can remain the same for both output modes while the XLR input pad compensates the transformer driver's closed-loop gain. The output-mode relay can select the appropriate path and pad together. No new approved requirement or output topology decision is created by this proposal.


## 11. Integrated line-stage reconciliation

The integrated candidate's maximum-volume T-pad insertion loss is approximately 6.02 dB, not unity. Its nominal connector gain includes the T-pad loss, approximately 6 dB tone-flat loss (or matched DIRECT reference pad), the ECC83S gain/follower block and the proposed output-stage correction. The resulting current estimates are +9.36 dB RCA and +9.98 dB XLR. These are analytical proposals, not measured performance. See `docs/G1_INTEGRATED_LINE_STAGE_AND_POWER_RECONCILIATION.md`, revision 0.8.

**Revision 0.8 correction:** Clarified that idealized unity-volume arithmetic in the source-level examples is not the integrated candidate's maximum-volume insertion factor.


**Revision 0.9:** Updated the integrated reconciliation reference to revision 0.2 after the MM phono branch currents were separated across the 250 V and 180 V candidate rails.


**Revision 0.10:** Updated cross-reference to the integrated reconciliation revision 0.4, which includes the corrected MM rail split and unresolved B+ branch-current schedule.


## 12. Phono-to-connector levels using the current output-gain candidates

The following combines the G2 candidate phono output levels with the current G1/G4 connector gains: +9.36 dB RCA and +9.98 dB differential XLR. The corresponding voltage factors are approximately 2.938 and 3.155. Values are maximum-volume, nominally flat/DIRECT small-signal estimates.

| Source case | Phono-stage output at 1 kHz | RCA connector estimate | XLR differential connector estimate |
|---|---:|---:|---:|
| Ortofon 2M Red MM, 5.5 mV reference | 0.642 V RMS | 1.89 V RMS | 2.03 V RMS |
| Denon DL-103, 1:16 SUT | 0.561 V RMS | 1.65 V RMS | 1.77 V RMS |
| Ortofon MC Quintet Red, 1:16 SUT | 0.935 V RMS | 2.75 V RMS | 2.95 V RMS |
| Ortofon MC Quintet Red, 1:32 SUT | 1.869 V RMS | 5.49 V RMS | 5.90 V RMS |

The Denon DL-103 1:32 case is intentionally omitted from the candidate table: with a provisional 47 kΩ secondary load it reflects approximately 45.9 Ω to the cartridge, below Denon's stated ≥100 Ω recommendation. The 1:16 Denon case reflects approximately 183.6 Ω; the Ortofon 1:32 case reflects approximately 45.9 Ω, above the Quintet Red's stated >20 Ω recommendation. These are ideal turns-ratio loading estimates, not final transformer loading results.

**Important overload distinction:** The table is reference-signal gain arithmetic, not proof of phono-stage or line-stage headroom. The Ortofon 1:32 case predicts 1.869 V RMS at the phono output before the volume attenuator. The phono stages, volume-buffer input, tone network and following line stage must tolerate this level plus record-velocity peaks without clipping. The volume control can reduce downstream level but cannot prevent overload in stages ahead of it. Transformer insertion loss, winding resistance, loading and frequency response are omitted.

The MM/MC connector values are not new requirements and do not approve the SUT or cartridge loading. They are integrated comparison cases to guide the remaining G2/G3/G4 overload and noise analysis.

**Revision 0.11:** Added connector-level MM/MC reference output estimates using the current RCA/XLR gain corrections. No phono or output-stage topology is approved.

**Revision 0.12 (2026-11-30T01:14:56+02:00; Git commit timestamp):** Corrected the Section 11 cross-reference to the current integrated reconciliation revision 0.8. The earlier reference to revision 0.1 was stale.


## 8. Supersession after D-022 through D-025 — 2026-11-30T18:08:55+02:00

The +9.36 dB RCA and +9.98 dB XLR connector-gain figures in Sections 4 and 7 are historical candidate arithmetic, not current-system predictions. They rely on the ECC83S gain-stage/cathode-follower circuit rejected as the final line-stage candidate by D-023 and on earlier XLR gain assumptions that do not represent the D-022 active ECC88 differential stage with its as-yet-undefined feedback network.

The representative source and amplifier data in this note remain useful as comparison cases, subject to their stated provenance and limitations. The approved 6–12 dB line-stage gain range, 5 V RMS minimum output capability, 10 kΩ performance test load and line-input impedance requirement are unchanged. No exact connector gain can currently be calculated from the approved requirements alone: the replacement tube-only line/tone recovery stage and active XLR closed-loop gain are not yet defined.

Recalculate the complete source-by-source gain and headroom budget after those two blocks have candidate schematics and operating points. Include the 50 kΩ T-pad's proposed 6.02 dB maximum-setting loss, the actual loaded tone/DIRECT transfer, the D-025 RCA stage gain, D-022 XLR differential feedback gain, and source/output impedances. Keep the 0.5 V and 2.0–2.1 V LINE cases as illustrative scenarios, not guaranteed source limits. The phono gain figures remain G2 candidate calculations and must retain their cartridge, overload and noise qualifications.

No approved requirement or decision is changed by this correction. G1 remains OPEN. No integrated simulation, physical measurement or performance verification is claimed.


## 9. G1 architecture gain target after D-023 — 2026-11-30T18:12:35+02:00

**Engineering recommendation (proposal):** carry **+10.0 dB connector-to-connector gain** as the target for both RCA and XLR modes, within the approved PERF-011 range of +6 to +12 dB. This target is not a calculated performance result for the present circuit, because the replacement line/tone recovery stage and D-022 XLR feedback network do not yet exist as complete circuits.

The conditional source arithmetic is:

| LINE source | Output at +10.0 dB net gain |
|---:|---:|
| 0.50 V RMS | 1.58 V RMS |
| 2.00 V RMS | 6.32 V RMS |
| 2.10 V RMS | 6.64 V RMS |

The gain needed to obtain 5.00 V RMS from 2.00 V RMS is 7.96 dB; from 2.10 V RMS it is 7.54 dB. Thus +10 dB provides 2.04 dB and 2.46 dB of ideal voltage margin respectively. A 0.50 V source reaches only 1.58 V; even +12 dB gives 1.99 V, so this source case cannot cover every amplifier sensitivity example. The 5 V RMS PERF-005 requirement remains a preamplifier output capability test, not a promise that every source/amplifier combination reaches rated amplifier power.

D-026 gives +22.644 dB active gain in the ideal-source quasi-static calculation into 100 kΩ. The MNA model with explicit source/grid-stopper cases gives +22.586 dB nominal and +22.517 dB stress. With the provisional 50 kΩ T-pad loss of 6.02 dB, tone-flat / matched DIRECT loss of 6.00 dB and D-025 RCA transfer of −0.612 dB, the conditional net RCA connector gain is **+10.012 dB ideal-source**, **+9.954 dB nominal MNA**, or **+9.885 dB stress MNA**. For XLR mode matching, carry **−0.612 dB** as the D-022 closed-loop differential-stage transfer target. The 6 dB tone loss and DIRECT reference matching are not synthesized or verified; the XLR feedback network is not designed. These are gain-allocation calculations, not a loaded-system performance result. The D-026 22 pF stage-2 grid-to-plate compensation and MNA results are documented in `docs/G1_ECC83S_GLOBAL_FEEDBACK_AC_MNA_REV0_3.md`.

The replacement line stage must demonstrate adequate headroom at the highest source level and maximum tone boost, while the output stages must independently satisfy their connector-level THD, output voltage and load requirements. No circuit is approved by this recommendation.


## 15. D-026 source-to-output scenario update — 2026-11-30T20:48:00+02:00

This section supersedes earlier +9.36 dB RCA / +9.98 dB XLR source-output arithmetic for current candidate planning; the historical record is retained.

### 15.1 Calculation boundary

D-026 active line-stage gain is +22.586 dB nominal MNA and +22.517 dB stress MNA. Subtract the candidate maximum-volume 50 kΩ T-pad loss (6.02 dB), candidate tone-flat or matched DIRECT reference-pad loss (6.00 dB), and D-025 parallel ECC99 RCA transfer (0.612 dB):

\[
G_{RCA,nom}=22.586-6.02-6.00-0.612=+9.954\,dB
\]
\[
G_{RCA,stress}=22.517-6.02-6.00-0.612=+9.885\,dB
\]

Voltage factors are 3.1456 nominal and 3.1207 stress. This remains conditional on unity transfer through the selector and volume buffer and the stated provisional losses. The MNA uses 1 kΩ source/1 kΩ grid stopper/5 pF node stray/10 pF output capacitance nominally and 5 kΩ/4.7 kΩ/15 pF/50 pF in the stress case. It is custom small-signal analytical MNA, not LTspice/SPICE. See `docs/G1_ECC83S_GLOBAL_FEEDBACK_AC_MNA_REV0_3.md` and `docs/G1_INTEGRATED_LINE_STAGE_AND_POWER_RECONCILIATION.md`.

### 15.2 LINE source cases, maximum volume, tone flat

| LINE input | RCA output, nominal | RCA output, stress |
|---:|---:|---:|
| 0.50 V RMS | 1.573 V RMS | 1.560 V RMS |
| 2.00 V RMS | 6.291 V RMS | 6.241 V RMS |
| 2.10 V RMS | 6.606 V RMS | 6.553 V RMS |

These are arithmetic connector-level estimates, not measured output or THD compliance. The 2.0–2.1 V RMS inputs are representative cases, not a guaranteed maximum input specification. At nominal gain, 5.00 V RMS requires approximately 1.5895 V RMS input. PERF-005 still requires the integrated output stage to deliver at least 5 V RMS at 1 kHz into 10 kΩ with THD ≤0.1%; the current integrated candidate has not demonstrated this.

### 15.3 Phono reference cases propagated through nominal RCA gain

| Cartridge / topology case | Phono-stage output | Conditional RCA connector level |
|---|---:|---:|
| Ortofon 2M Red, MM candidate | 0.642 V RMS | 2.019 V RMS |
| Denon DL-103, 1:16 SUT candidate | 0.561 V RMS | 1.765 V RMS |
| Ortofon MC Quintet Red, 1:16 SUT candidate | 0.935 V RMS | 2.941 V RMS |
| Ortofon MC Quintet Red, 1:32 SUT candidate | 1.869 V RMS | 5.879 V RMS |

These are reference-signal gain calculations, not phono overload/noise results. In the 1:32 case, 1.869 V RMS already exists at the phono output before the common volume control; upstream stages must tolerate record-velocity peaks. SUT cases remain conditional on transformer ratio, loading and bandwidth.

### 15.4 XLR and tone-extrema qualifications

The D-022 closed-loop differential-stage transfer of −0.612 dB remains a mode-matching **target**. If achieved under the same load and frequency conditions, XLR would nominally match the +9.954 dB RCA allocation; this is not an XLR gain prediction because the feedback circuit, stability, loaded response and differential behavior are not designed or simulated. Do not copy the RCA results into XLR acceptance evidence.

The restricted-range tone candidate is described as providing just under +6 dB maximum boost, but the network is not synthesized. +6 dB is a voltage factor of 1.995; applied arithmetically to the 2.10 V source case, the connector demand could approach 13.18 V RMS before volume attenuation. This is an upper-bound illustration, not a network prediction or required output. G3 must calculate actual tone extrema; G4 must establish output-stage swing/headroom and THD.

### 15.5 Disposition

- RCA gain values are conditional calculations, not verified connector gains.
- XLR −0.612 dB remains a target only.
- These scenarios do not establish PERF-002 harmonic-THD or PERF-005 maximum-output compliance.
- The approved harmonic-THD method remains 10 Hz–200 kHz, harmonics 2–10 where within bandwidth; no analyzer model or physical THD measurement is claimed.
- Exact tone synthesis, XLR feedback, full output-stage loading, tube spread, tolerance and integrated simulation remain mandatory downstream work at G3/G4/G7/G8.
