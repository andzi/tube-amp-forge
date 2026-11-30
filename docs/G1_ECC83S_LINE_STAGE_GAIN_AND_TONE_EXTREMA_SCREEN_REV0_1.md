# G1 ECC83S Line Stage — Integrated Source, Tone-Extreme and Headroom Screen

**Created:** 2026-11-30T10:45:00+02:00  
**Revision:** 0.1  
**Status:** Preliminary analytical Koren-model calculation; candidate only  
**Gate:** G1 OPEN  
**Requirements:** PERF-001 through PERF-005, PERF-011, IN-007, OUT-002, OUT-007  
**Calculation script:** `analysis/line_stage/ecc83_source_tone_extrema_screen.py`  
**Authority:** `docs/FINAL_REQUIREMENTS.md` revision 0.5; D-021 records approval of revision 0.4 and revision 0.5 states that it changes governance metadata only.

## 1. Objective

Calculate the existing ECC83S line-stage candidate's signal level, nonlinear distortion and grid-bias margin when connected to the proposed maximum-volume T-pad and restricted-range passive tone-control gain allocation. This closes a necessary part of the source-to-line-stage headroom screen; it does not establish connector-level compliance.

## 2. Inputs and evidence classification

### Approved requirements

- PERF-002: THD ≤0.01% at 1 kHz, 1 V RMS at the output connector into 10 kΩ.
- PERF-005: at least 5 V RMS at 1 kHz into 10 kΩ at THD ≤0.1%.
- PERF-011: connector-to-connector line-stage gain between 6 and 12 dB.
- PERF-001: 10 Hz–50 kHz response +0/−0.5 dB at 1 V RMS into 10 kΩ.

### Provisional source and tone cases

- 2.1 V RMS LINE source: representative stress scenario from the source/gain note, not an approved maximum source level.
- 50 kΩ T-pad at maximum setting: 6.02 dB insertion loss, so the voltage ratio is approximately 0.5.
- Restricted-range passive tone network: approximately 6 dB flat-position insertion loss; maximum boost is just under 6 dB relative to flat, so its absolute maximum-boost transfer approaches unity. Exact project-specific R/C values and pot tracks have not been synthesized.
- Resulting ECC83S first-grid input:
  - Tone flat: (2.1(0.5)10^{-6/20}=0.5263\;V_{RMS}).
  - Maximum boost: (2.1(0.5)(1.0)=1.0500\;V_{RMS}).

These are ideal voltage-ratio calculations. They omit the tone network's actual source impedance, frequency-dependent transfer, control interaction, tolerance, buffer loading and parasitics.

### ECC83S line-stage candidate

- B+ = 250 V.
- Gain-stage plate resistor = 47 kΩ.
- Gain-stage cathode resistor = 2.26 kΩ, unbypassed.
- Follower cathode resistor = 40.2 kΩ.
- Follower grid reference = 80 V; grid return = 1 MΩ.
- Interstage grid-current resistance = 2 kΩ.
- JJ ECC83S Koren parameters from `simulation/models/JJ_Triodes_Koren.lib`.
- 1 kHz quasi-static phase-domain calculation using the repository solver equations.
- Follower output loads examined: 50 kΩ stress case, 100 kΩ proposed minimum interface and 1 MΩ proposed nominal interface.

The model is not validated against manufacturer curves over the signal trajectory. The calculation is analytical quasi-static evaluation, not LTspice/SPICE or physical measurement.

## 3. Source-to-grid calculation

| Condition | LINE source | T-pad ratio | Tone-network ratio | ECC83S grid input |
|---|---:|---:|---:|---:|
| Flat tone, maximum volume | 2.1 V RMS | 0.5 | 0.5012 | 0.5263 V RMS |
| Maximum boost, maximum volume | 2.1 V RMS | 0.5 | ≈1.0 | 1.0500 V RMS |

The maximum-boost case is the more severe headroom condition. It is not a mandated acceptance test because neither a 2.1 V maximum source nor the maximum-boost/full-volume combination is an approved operating requirement.

## 4. Nonlinear results

The repository's quasi-static ECC83S solver equations were evaluated at 1 kHz. The results below are at the follower output before the dedicated RCA/XLR output stage.

| Tone setting | Load | Follower output | H2–H10 THD | Follower Vgk range |
|---|---:|---:|---:|---:|
| Flat | 50 kΩ | 6.610 V RMS | 0.6531% | −1.082 to −0.470 V |
| Flat | 100 kΩ | 6.642 V RMS | 0.6676% | −1.033 to −0.513 V |
| Flat | 1 MΩ | 6.671 V RMS | 0.6776% | −0.989 to −0.552 V |
| Maximum boost | 50 kΩ | 13.122 V RMS | 1.4176% | −1.425 to −0.199 V |
| Maximum boost | 100 kΩ | 13.188 V RMS | 1.4482% | −1.316 to −0.279 V |
| Maximum boost | 1 MΩ | 13.247 V RMS | 1.4687% | −1.222 to −0.353 V |

The model predicts no positive-grid current at these exact operating points. At maximum boost and the 50 kΩ stress load, the least-negative follower grid-to-cathode voltage is only about −0.199 V. At the 1 MΩ nominal-load proposal it is about −0.353 V. These are model-derived margins, not guaranteed tube limits.

The lighter 1 MΩ load gives slightly higher output voltage and THD in this quasi-static model. This is a result of the particular follower/load interaction, not a universal rule.

## 5. Check at the approved output test levels — conditional mapping

To understand the relevance to the connector tests, the internal follower output was separately solved for exactly 1 V RMS and 5 V RMS, with the 1 MΩ proposed nominal output-stage input load:

| Internal follower output | Required ECC83S grid input | Calculated H2–H10 THD |
|---:|---:|---:|
| 1.000 V RMS | 78.77 mV RMS | 0.09885% |
| 5.000 V RMS | 394.17 mV RMS | 0.50165% |

At 1 V RMS, the model result is approximately 9.9 times the PERF-002 numerical limit of 0.01%. At 5 V RMS, it is approximately five times the PERF-005 limit of 0.1%.

**This is not a connector-level compliance failure finding.** The calculations stop at an internal follower node. The actual output-stage transfer, load reflected into this node, any feedback boundary, and any global feedback enclosing this stage are not defined. If the output stage has approximately unity net gain and no loop encloses the ECC83S stage, these results are a serious warning that the candidate cannot meet the THD limits. Local feedback confined to the downstream output stage cannot be assumed to cancel distortion generated upstream.

For the conditional unity-output-stage mapping, a 1 V internal output at the tone-flat, maximum-volume setting corresponds to approximately 0.314 V RMS at the LINE input. This is a calculated scenario, not an approved test-source level.

## 6. Engineering interpretation

1. The existing ECC83S candidate has a material nonlinear-distortion warning even near the 1 V internal-output condition relevant to PERF-002.
2. At the representative 2.1 V LINE source and maximum volume, the candidate predicts about 6.6 V RMS at the internal follower with tone flat and about 13.2 V RMS at maximum boost.
3. The maximum-boost case approaches positive-grid operation, especially under the 50 kΩ stress load, although the Koren model predicts no grid current at the sampled condition.
4. Reducing the load from 1 MΩ to 50 kΩ does not remove the distortion problem in these calculations.
5. The 2.1 V source/full-volume stress case is not itself a formal requirement; normal volume attenuation can reduce internal drive. The 1 V/5 V THD calculations are more directly relevant, but still remain internal-node estimates.
6. No gain, tone network, tube operating point or feedback architecture is selected or approved by this note.

## 7. Next necessary work and blockers

- The exact passive tone-network component values and control laws are still absent. Therefore the exact loaded transfer function, frequency-dependent maximum boost, and worst-case 10 Hz–50 kHz response cannot be calculated yet.
- The complete output-stage input impedance and feedback boundary must be specified before translating internal-node distortion into connector-level THD.
- The ECC83S Koren model must be validated against digitized JJ ECC83S manufacturer curves in this operating region before its distortion prediction can be trusted.
- A complete schematic/netlist and a validated model are prerequisites for an LTspice transient/FFT calculation. No such simulation is claimed here.

No user decision is needed to preserve these findings. The exact tone-control boost/cut range and output-stage impedance/feedback definitions remain design choices that must be resolved before those particular calculations can be closed.

## 8. Safety

The 250 V B+ domain is potentially lethal. This analysis does not authorize construction, live probing or servicing. Any later hardware work requires a competent person, appropriately rated equipment, safe discharge procedure and voltage verification. Protective earth must remain bonded.

## 9. Verification record

**Performed:** source-to-grid gain arithmetic; quasi-static numerical ECC83S Koren calculation at tone-flat and maximum-boost candidate levels; load sweep at 50 kΩ, 100 kΩ and 1 MΩ; inversion for 1 V and 5 V internal follower output.

**Not performed:** exact passive tone-network synthesis, JJ ECC83S curve digitization/model validation, LTspice/SPICE simulation, Monte Carlo, physical measurement, safety review, hardware work, component selection or gate approval.

G1 remains OPEN.
