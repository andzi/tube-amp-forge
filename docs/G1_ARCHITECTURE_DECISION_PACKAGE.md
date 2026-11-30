# G1 System Architecture Decision Package

**Revision:** 0.1  
**Recorded:** 2026-11-30T21:05:00+02:00 (Europe/Vilnius)  
**Status:** User-approved G1 system architecture baseline; downstream implementation gates remain open  
**Authority:** Approved requirements baseline `docs/FINAL_REQUIREMENTS.md` revision 0.4; user-approved G1 architecture decision D-027  
**Purpose:** Consolidate the system-level architecture, interfaces, conditional gain allocation, power-domain envelope, unresolved interfaces and recommended architecture choices into one G1 review artifact.

> **Approval recorded:** The user explicitly approved this package revision 0.1 on 2026-11-30. The approval is recorded as D-027 in `project/DECISIONS.md`. It passes G1 only; it does not amend requirements, freeze detailed component choices, close subsystem gates, authorize construction or claim simulation/measurement/safety verification.

## 1. G1 scope and disposition

The G1 exit definition in `docs/ARCHITECTURE_AND_WORKFLOW.md` is the system block diagram, source/load interfaces, gain/power budget and approved architecture decisions. Detailed subsystem implementation belongs to its assigned later gates.

G1 evidence assembled here:
- Functional signal/control architecture and operating states.
- Input/output interface schedule, with requirements distinguished from provisional design cases.
- Source-to-output gain allocation and explicit uncertainty.
- Rail-separated B+ and heater load envelope, with unknown supply ratings left open.
- Architecture recommendations, alternatives, risks and downstream ownership.

**G1 gate state: PASSED by explicit user approval on 2026-11-30 (D-027).** Approval covers the system-level architecture statements in Section 8 only; it does not approve detailed G2–G8 designs or their verification.

## 2. Recommended functional architecture

### 2.1 Signal path

```text
LINE 1 L/R ────────────────────────────────┐
LINE 2 L/R ────────────────────────────────┤
MM INPUT L/R -> MM gain + RIAA -> line-level┤
MC INPUT L/R -> MC front end + RIAA -> line-┤
BLUETOOTH -> receiver / analog line output ─┘
                                             |
                                  MANUAL RELAY SOURCE SELECT
                                             |
                                  COMMON STEREO VOLUME
                                  manual + remote volume only
                                  (50 kΩ relay T-pad candidate)
                                             |
                                  TUBE VOLUME BUFFER
                                  (terminates T-pad)
                                             |
                                  PASSIVE BASS/TREBLE NETWORK
                                  PHYSICAL DIRECT bypass
                                  matched reference pad in DIRECT
                                             |
                                  TUBE LINE GAIN / RECOVERY
                                  D-026 ECC83S global-feedback candidate
                                             |
                                  BREAK-BEFORE-MAKE OUTPUT SELECT
                                      /                 \
                                     /                   \
                       DEDICATED RCA STAGE        DEDICATED TRUE-BALANCED XLR
                       D-025 parallel ECC99       D-022 active ECC88 differential
                                     \                   /
                                      \                 /
                                   OUTPUT MUTE / DC-FAULT CONTROL
                                             |
                                     SELECTED OUTPUT CONNECTORS

Post-output high-impedance isolated signal sense (selected mode)
                    -> left/right detectors -> two 6E5 indicators
```

All blocks above are at functional level. D-022, D-025 and D-026 are engineering-selected working candidates under delegated development authority, not frozen circuits or user-approved gate decisions. MC implementation, volume hardware, tube volume-buffer implementation, tone network, XLR feedback and mute/DC-detection circuits remain open at their assigned gates.

### 2.2 Control and state requirements

| Function | Required behavior | Proposed implementation / open detail |
|---|---|---|
| Source selection | Manual selection; relay signal switching; no remote source selection | Relay selector after source-specific phono front ends; define contact grounding and mute sequencing at G3/G6 |
| Volume | One common stereo volume; manual and remote volume control only | 50 kΩ relay T-pad is the leading candidate; compare motorized pot at G3 |
| Tone | Passive bass/treble with physical DIRECT bypass | Relay/mechanical bypass; matched 6 dB reference pad is provisional only |
| Output mode | RCA or XLR selectable; simultaneous operation not required | Break-before-make relay ahead of dedicated output stages; mute during transitions |
| Indicators | One 6E5 per channel | Post-output selected-mode sensing through isolated high-impedance detectors; detailed detector at G3 |
| Mute/fault | Fail-safe mute; control-power loss must not leave an unsafe output state | Default-safe relay concept; actual DC threshold, relay contacts and single-fault response remain G4/G6 |

## 3. Interface schedule

Status labels: **Confirmed** = approved requirement; **Candidate** = engineering working choice; **Proposal** = not approved; **Open** = definition remains incomplete.

| Interface | Current controlled definition | Status / owner |
|---|---|---|
| LINE 1 / LINE 2 | Two stereo RCA line inputs; input impedance ≥47 kΩ, 100 kΩ preferred | Confirmed requirement; electrical implementation G3 |
| MM input | Dedicated MM input; 47 kΩ load; 100 pF connector capacitance remains proposed | 47 kΩ and RIAA baseline confirmed; capacitance closure G2 |
| MC input | Dedicated MC input; candidate selectable 40–500 Ω, ~100 Ω candidate | Proposal; cartridge/load approval and SUT-vs-active comparison G2 |
| Bluetooth | Separately selectable receiver with analog stereo line output | Function confirmed; output level, impedance, codec, grounding/isolation open G1/G2 |
| Source selector | Manual relay source selection; no XLR inputs | Confirmed; proposed selector after phono front ends |
| Volume | Common stereo manual/remote volume; remote adjusts volume only | Confirmed behavior; 50 kΩ T-pad candidate and tube buffer proposal, G3 |
| Tone / DIRECT | Passive bass/treble; physical DIRECT bypass | Confirmed behavior; exact insertion loss, matching and switch topology G3 |
| RCA output | Stereo unbalanced; PERF-007 ≤150 Ω from 20 Hz–20 kHz | Confirmed; 10 kΩ is performance-test load, not yet minimum operating load |
| XLR output | True-balanced active differential or transformer secondary; output measured differentially pins 2–3 | Confirmed function; ≥5 V RMS at 1 kHz into 10 kΩ at ≤0.1% THD is the approved maximum-output test; leg/common-mode/CMRR definition G4 |
| Output mode | RCA/XLR selectable; simultaneous operation not required | Confirmed; break-before-make relay candidate |
| Output load | 10 kΩ mandatory performance test condition | Confirmed; minimum normal operating load not specified; G4 must establish compatibility envelope |
| Cable load | No approved cable capacitance or length limit | Open; use documented representative cases at G4, do not invent a universal limit |
| 6E5 indicators | Two indicators, one per channel | Feature confirmed; detector reference, calibration, ballistics and loading G3 |
| Safety/control | PE, isolation, stored-energy and fail-safe requirements remain mandatory | Confirmed safety principles; qualified design review G6 |

### 3.1 Representative load cases

The 10 kΩ load is the approved performance-test condition for the specified line-stage tests. It is not automatically a minimum normal operating load. Published amplifier examples already recorded in `docs/G1_SYSTEM_ARCHITECTURE.md` include 10 kΩ, 12 kΩ, 20 kΩ and 100 kΩ input impedances. These examples justify retaining a range of resistive design cases; they do not define the entire market.

**G1 recommendation:** carry 10 kΩ as the conservative resistive design case for preliminary output-stage development, plus 12 kΩ, 20 kΩ, 47 kΩ and 100 kΩ comparative cases. Do not label 10 kΩ as the user's minimum operating-load requirement without explicit approval. G4 owns the final representative load/cable envelope and XLR differential/per-leg loading conventions.

## 4. Gain budget and source-level scenarios

### 4.1 Approved gain requirement and recommended system target

PERF-011 specifies 6–12 dB line-stage gain. For system budgeting, interpret this as the net connector-to-connector line-path gain at the stated reference conditions, not the internal gain of an individual tube block. This interpretation must be confirmed in the detailed measurement definition before verification.

**Engineering recommendation:** target approximately +10.0 dB net connector-to-connector gain in both RCA and XLR modes. It is within PERF-011 and provides useful margin for representative 2.0–2.1 V RMS line sources. This is a target, not a measured result or a proven integrated-circuit capability.

### 4.2 Conditional RCA allocation

Current D-026 MNA active gain and provisional block losses:

| Contribution | Nominal | Stress | Evidence status |
|---|---:|---:|---|
| D-026 active line-stage gain | +22.586 dB | +22.517 dB | Analytical small-signal MNA |
| 50 kΩ T-pad at maximum setting | −6.020 dB | −6.020 dB | Candidate design value |
| Tone-flat / matched DIRECT reference pad | −6.000 dB | −6.000 dB | Unsynthesized candidate assumption |
| D-025 RCA stage transfer | −0.612 dB | −0.612 dB | Candidate analytical estimate at stated 10 kΩ condition |
| **Conditional net RCA allocation** | **+9.954 dB** | **+9.885 dB** | Conditional arithmetic, not integrated verification |

[
G_{RCA,nom}=22.586-6.020-6.000-0.612=+9.954\,\mathrm{dB}
]
[
G_{RCA,stress}=22.517-6.020-6.000-0.612=+9.885\,\mathrm{dB}
]

The earlier ideal-source quasi-static calculation gives +10.012 dB; it is not the MNA result and must not be conflated with it. The MNA nominal/stress voltage factors are approximately 3.1456 / 3.1207.

### 4.3 LINE source scenarios

At maximum volume and nominal conditional RCA gain:

| LINE input | Conditional RCA output |
|---:|---:|
| 0.50 V RMS | 1.573 V RMS |
| 2.00 V RMS | 6.291 V RMS |
| 2.10 V RMS | 6.606 V RMS |

At stress gain, corresponding outputs are 1.560 V, 6.241 V and 6.553 V RMS. The 0.50 V, 2.00 V and 2.10 V inputs are representative design cases, not guaranteed source limits. The 2.10 V case is grounded in the cited Audiolab example in the architecture source register; it is not a universal maximum.

At +9.954 dB, a 5.00 V RMS output requires approximately (5/3.1456=1.5895\,\mathrm{V_{RMS}}) input under the same assumptions. This arithmetic does not establish PERF-005 compliance: the actual output stage must deliver ≥5 V RMS at 1 kHz into 10 kΩ with THD ≤0.1%.

### 4.4 Phono reference cases

The existing G2 reference phono-stage outputs propagated through the same nominal conditional RCA factor are:

| Reference case | Phono-stage output | Conditional RCA output |
|---|---:|---:|
| Ortofon 2M Red MM candidate | 0.642 V RMS | 2.019 V RMS |
| Denon DL-103, 1:16 SUT candidate | 0.561 V RMS | 1.765 V RMS |
| Ortofon MC Quintet Red, 1:16 SUT candidate | 0.935 V RMS | 2.941 V RMS |
| Ortofon MC Quintet Red, 1:32 SUT candidate | 1.869 V RMS | 5.879 V RMS |

These are reference-signal gain calculations only. They are not overload, noise, cartridge-population or compliance results. The 1:32 case requires explicit upstream peak-headroom analysis at G2.

### 4.5 XLR status

D-022's −0.612 dB differential closed-loop transfer remains a mode-matching target only. The feedback network has not been designed, and no loaded XLR connector gain is established. The RCA tables must not be copied as XLR predictions. G4 must calculate and verify differential gain, leg symmetry, common mode, CMRR, output impedance and cable-load stability.

### 4.6 Tone-boost and headroom dependency

The passive tone candidate is described as having maximum boost just under +6 dB, but the network has not been synthesized. A +6 dB arithmetic factor is 1.995; applied to 2.10 V RMS with no volume attenuation, the provisional flat-path output demand would be about 13.18 V RMS. This is an upper-bound illustration, not a prediction of the unsynthesized network. Exact tone extrema are G3 work; output-stage swing and THD at those conditions are G4 work.

**Gain disposition:** the +10 dB connector-to-connector value is the G1 design target recommendation. The present RCA candidate's +9.954 dB nominal / +9.885 dB stress figures are conditional allocations. XLR gain is not yet calculated. No PERF-001…PERF-015 performance compliance is claimed.

## 5. Power-domain architecture and candidate load envelope

### 5.1 Supply architecture

The project shall use a **dedicated preamplifier power-supply architecture**, separate from any power-amplifier supply. Within the preamplifier, keep PHONO, line/output, indicator and low-voltage/digital functions as deliberately segregated domains.

PH-005 requires a separate filtered PHONO B+ branch. Whether that branch uses a shared tube rectifier with dedicated filtering or a dedicated rectifier/transformer is not decided by this G1 package; the comparison remains assigned to G2/G5. PSU-001 requires a vacuum-tube rectifier for B+. The exact transformer, secondary voltages, rectifier, reservoir/filter, winding partition and heater reference remain G5 calculations, not G1 ratings.

The 250 V and 180 V values below are provisional candidate operating domains, not approved rail specifications or transformer secondary voltages.

### 5.2 Candidate B+ load

The current D-026-inclusive screening schedule is:

| Provisional B+ domain | Included candidate functions | Current | Nominal DC power |
|---|---|---:|---:|
| 250 V | MM input gain, MM post-RIAA stage, D-025 ECC99 RCA, 6E5 planning load, D-026 line stage | 96.590–96.690 mA | 24.148–24.173 W |
| 180 V | MM RIAA followers, volume buffers, D-022 active ECC88 XLR | 106.814–126.214 mA | 19.227–22.719 W |
| **Total across unlike rails** | — | **203.404–222.904 mA** | **43.374–46.891 W** |

Cross-check:
- Current: 96.590 + 106.814 = 203.404 mA; 96.690 + 126.214 = 222.904 mA.
- Power is summed rail by rail: (P=\sum V_i I_i). It is incorrect to multiply the mixed-rail total current by one voltage.

This is a candidate load sum, not a guaranteed maximum. It excludes tolerance, tube spread, ageing, startup, mains variation, unmodelled control loads, regulator/dropper dissipation and PSU losses. The candidate line-stage and output operating points still require their owning-gate checks.

### 5.3 Heater load

The current 18-tube candidate complement is:
- 6 × ECC83S: 11.34 VA at 6.3 V / 0.30 A each.
- 8 × E88CC: 15.12 VA at 6.3 V / 0.30 A each.
- 2 × ECC99: 10.08 VA at 6.3 V / 0.80 A each.
- 2 × 6E5: 3.78 VA at 6.3 V / 0.30 A each.

**Audio and indicator heater subtotal: 40.32 VA** (6.40 A aggregate at 6.3 V across candidate winding groups).

Rectifier heater alternatives are additional and separate:
- EZ81: 6.3 V / 1.0 A = 6.30 VA; combined nominal arithmetic total 46.62 VA.
- GZ34S: 5.0 V / 1.9 A = 9.50 VA; combined nominal arithmetic total 49.82 VA.

These are nominal heater VA sums, not transformer ratings. Winding RMS current, regulation, startup, temperature rise, heater-to-cathode stress and insulation must be calculated at G5/G6. Rectifier heater isolation must be respected; do not casually combine it with audio heater windings.

### 5.4 Power items intentionally not specified at G1

No transformer VA, secondary RMS current, mains range, reservoir capacitance, rectifier peak current/PIV margin, ripple, startup voltage, bleeder value, thermal margin or winding insulation rating is selected here. The exact PSU topology and those values remain G5 work. No live measurement or safety validation is implied.

## 6. Architecture alternatives and recommendations

| Decision area | Alternatives | G1 recommendation | Status |
|---|---|---|---|
| Phono/source routing | Phono before selector; selector before phono | Put MM/MC gain/RIAA before line-level selector so each front end receives appropriate loading | Recommend; MC topology remains G2 |
| Volume | Motorized precision pot; relay resistor ladder | Continue 50 kΩ relay T-pad candidate with tube termination buffer; compare motorized pot at G3 | Candidate, not approved |
| Tone/DIRECT | Passive network always in path; physical bypass | Retain physical bypass; matched reference pad only if transfer matching is demonstrated | Requirement confirmed; implementation open |
| Output architecture | Separate RCA/XLR stages; shared output buffer | Separate dedicated stages as preferred first architecture | Confirmed preference D-003; detailed comparison G4 |
| RCA stage | Single ECC99 section; paralleled ECC99 sections with ballast; shared-stage derivation | Continue D-025 ballasted parallel-section ECC99 candidate | Engineering-selected D-025; verification open |
| XLR stage | Active ECC88 differential; transformer LL1970; single-ended plus phase splitter | Continue D-022 active differential ECC88 as lead candidate; retain LL1970 fallback comparison | Engineering-selected D-022; verification open |
| Line/tone recovery | Former D-023 stage; D-026 two-gain-stage global-feedback ECC83S | Continue D-026 candidate | Engineering-selected D-026; verification open |
| B+ | Tube rectifier mandatory; PHONO separate filtered branch; shared vs dedicated PHONO rectifier/transformer | Dedicated preamplifier PSU; separate filtered PHONO branch; complete PHONO supply comparison at G2/G5 | Dedicated preamp PSU follows user's instruction; internal PHONO rectifier split unresolved |
| Heaters | AC, DC, hybrid; separate/elevated windings | Preserve options until H-K/noise/winding calculations | Open, G5 |
| Mute/fault | Relay mute, DC sensing, control logic | Fail-safe mute architecture with independent hardware-safe state | Recommendation, G4/G6 |

## 7. Principal risks and controls

| Risk | Current exposure | Control / owner |
|---|---|---|
| Gain allocation depends on unsynthesized 6 dB tone/DIRECT reference loss | Connector gain may shift materially when loaded tone network is designed | Exact two-port synthesis and DIRECT matching at G3 |
| XLR closed-loop transfer is only a target | RCA/XLR gain match, CMRR, output impedance and stability not established | Complete differential feedback design and loaded analysis at G4 |
| 10 kΩ is test load, not a defined minimum operating load | Unknown amplifier/cable compatibility outside test condition | Establish resistive and capacitive load envelope at G4 |
| Candidate B+ totals omit variation/startup and PSU losses | Supply could be undersized if treated as transformer rating | Recalculate with selected operating points, rectifier curves and transformer data at G5 |
| Heater groups and H-K stresses not closed | Hum, insulation and tube-life risks | Per-tube heater-domain, waveform, H-K and fault analysis at G5/G6 |
| Relay/mute failure modes unresolved | Switching transient or DC fault could reach power amplifier | Default-safe state, DC fault detection and single-fault review at G4/G6 |
| Phono and digital/mains coupling | Noise, hum, RF ingress and crosstalk | Segregated current loops, shielding and layout review at G6/G7 |
| Candidate tube models not fully validated | Predicted THD/headroom may be optimistic | Manufacturer-curve validation, tolerance and physical verification at G7/G8/G10/G11 |

## 8. G1 decision requests

The engineering recommendation is to accept the functional architecture in Section 2 as the G1 system-level baseline, with the candidate status and unresolved details explicitly preserved.

The user-approved material architecture statements are:
1. Dedicated preamplifier PSU, not shared with a power amplifier; internally segregated PHONO, line/output, indicator and low-voltage/digital domains.
2. Dedicated RCA and true-balanced XLR output stages, selectable so only the selected mode is connected.
3. D-026/D-025/D-022 remain the working line/RCA/XLR candidate blocks for downstream engineering, not frozen circuits.
4. Common stereo volume and physical passive-tone DIRECT behavior are retained; current T-pad, buffer and reference-pad are implementation proposals.
5. Approximately +10 dB net connector-to-connector line gain is the recommended design target within PERF-011, subject to complete loaded analysis.
6. 10 kΩ remains the mandatory performance-test load; no minimum normal operating load is silently introduced.

The approval does not extend to detailed circuit values, transformer ratings, safety construction or later-gate verification. Any unapproved implementation detail remains a proposal.

## 9. Gate ownership and next work

| Work | Gate | G1 treatment |
|---|---|---|
| MM/MC loading, SUT/active comparison, phono noise/overload/RIAA | G2 | Carry interfaces and dependencies; not G1 exit blocker |
| Volume hardware, exact tone network, DIRECT matching, indicator detector | G3 | Functional blocks/interfaces only |
| Complete RCA/XLR circuits, feedback, CMRR, output impedance, load/cable stability, mute interface | G4 | Functional output architecture and test load only |
| Transformer, rectifier, filter, PHONO supply split, heater windings/references/startup | G5 | Domain-level nominal loads only |
| Qualified safety/EMC, PE, insulation, enclosure, single faults | G6 | Carry constraints; no G1 safety sign-off |
| Integrated schematic/BOM, model provenance, integrated simulation and tolerance verification | G7/G8 | Not G1 exit evidence |
| Design release/prototype/measured validation | G9–G11 | Not G1 exit evidence |

## 10. Evidence classification and limitations

- **Confirmed requirements:** values and functions explicitly identified as confirmed in `docs/REQUIREMENTS.md` and `docs/FINAL_REQUIREMENTS.md`.
- **Engineering-selected candidates:** D-022, D-025 and D-026; candidate status does not mean approved circuit.
- **Analytical calculations:** MNA gain, source propagation, rail current/power arithmetic and heater VA sums under stated assumptions.
- **Assumptions/proposals:** T-pad insertion loss, 6 dB tone/DIRECT reference loss, volume-buffer interface, XLR −0.612 dB feedback target, provisional 250 V/180 V operating domains and load cases above 10 kΩ.
- **Not performed in this package:** LTspice/SPICE simulation, physical measurement, transformer design, qualified safety/EMC assessment, hardware build or gate approval.

## 11. Source artifacts

- `docs/ARCHITECTURE_AND_WORKFLOW.md` — controlling gate definitions.
- `docs/REQUIREMENTS.md` and `docs/FINAL_REQUIREMENTS.md` — requirements and verification conditions.
- `project/DECISIONS.md` — D-003, D-016–D-026 and decision governance.
- `docs/G1_SYSTEM_ARCHITECTURE.md` — detailed functional architecture and representative interface source register.
- `docs/G1_SOURCE_AND_GAIN_BUDGET.md` — source and gain arithmetic, including Section 15 conditional update.
- `docs/G1_INTEGRATED_LINE_STAGE_AND_POWER_RECONCILIATION.md` — candidate rail/current/power reconciliation.
- `docs/G1_CANDIDATE_TUBE_COMPLEMENT_AND_POWER_BUDGET.md` — candidate tube and heater loads.
- `docs/G1_REMAINING_WORK_REVIEW.md` — G1 exit evidence and downstream gate ownership.

**Disposition:** This package is the user-approved G1 system-architecture baseline (D-027). Approval is limited to the functional architecture and six statements in Section 8. No requirements baseline amendment, detailed circuit topology, component value, transformer rating, construction authorization or downstream-gate approval is implied.
