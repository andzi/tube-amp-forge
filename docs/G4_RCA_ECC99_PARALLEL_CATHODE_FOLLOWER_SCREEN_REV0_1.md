# RCA ECC99 Parallel Cathode-Follower — Nonlinear and Impedance Screen

**Revision:** 0.1  
**Created:** 2026-11-30T10:58:39+02:00 (Europe/Vilnius)  
**Status:** Preferred engineering candidate under delegated authority; verification open  
**Supersedes:** Single-triode-per-channel working candidate D-024 for further development; D-024 retained as historical record  
**Gate:** G4 output stage / G1 integrated architecture  
**Requirements:** OUT-001, OUT-003, OUT-004, OUT-006, OUT-007, OUT-008, PERF-001 through PERF-005, PERF-007, PERF-011  
**Calculation script:** `analysis/rca/ecc99_parallel_cathode_follower_screen.py`  
**Evidence class:** Quasi-static nonlinear Koren-model calculation and small-signal analytical estimates. Not SPICE, measurement or a verified design.

## 1. Engineering selection

Carry **one JJ ECC99 per channel with both triode sections paralleled** as the preferred RCA output candidate:

- B+ = 250 V to both plates.
- Both grids driven in phase from the line-stage signal.
- Each cathode connects to the common output node through a 22 Ω ballast resistor.
- Common output node returns to signal reference through 2.8 kΩ.
- Grid DC reference = +96.41 V.
- Nominal current = 17.85 mA per triode, 35.69 mA per channel.
- Output coupling capacitor = 220 µF, positive terminal toward the output node.
- Acceptance load = 10 kΩ.

The 22 Ω individual cathode ballast resistors are included to reduce sensitivity to section-current mismatch; their adequacy must still be checked with section-mismatch analysis. This is a more demanding B+ load than the single-section D-024 candidate, but it improves the calculated 1 V THD margin and lowers output impedance without adding a tube or heater load.

## 2. Sources and model provenance

- JJ Electronic ECC99 datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc99.pdf
- JJ typical point: (U_a=150,V), (U_g=-4,V), (I_a=18,mA), (g_m=9.5,mA/V), (r_p=2.3,k\Omega), (mu=22). Limiting plate dissipation 3.5 W/triode, cathode current 60 mA, heater-to-cathode voltage 200 V, heater 6.3 V / 0.8 A.
- Curated third-party Koren model: `simulation/models/JJ_Triodes_Koren.lib`, parameters (mu=23.21), (EX=1.482), (KG1=460.3), (KP=178.32), (KVB=300), (VCT=0). Repository validation reports close typical-point agreement for ECC99, but this model is not manufacturer-supplied or JJ-endorsed.

At the selected point, the model predicts per-triode (g_m=9.667,mA/V) and (r_p=2.345,k\Omega), close to the JJ typical values. This checks only the typical operating point, not section matching, ageing or the full waveform trajectory.

## 3. Quiescent point and dissipation

With (I_a=17.8458,mA) per section, the common cathode/output node is:

[
V_{out,Q}=2 I_a R_k=2(17.8458,mA)(2.8,k\Omega)=99.937,V
]

Each section cathode is above the common node by the 22 Ω ballast drop:

[
V_{k,Q}=99.937+(17.8458,mA)(22\,\Omega)=100.329,V
]

The corresponding per-section anode-to-cathode voltage is 149.671 V and grid-to-cathode voltage is −3.919 V. Per-triode plate dissipation is 2.671 W, 0.829 W below the 3.5 W limit. The common 2.8 kΩ resistor dissipates 3.567 W nominally; a 10 W rating class is a starting point only, subject to ambient derating and thermal review. Each 22 Ω ballast resistor dissipates approximately 7 mW nominally.

Total B+ current is 35.69 mA per channel, 71.38 mA stereo. Heater load remains two ECC99 heaters: 1.60 A at 6.3 V, 10.08 VA stereo.

## 4. 1 kHz nonlinear results

The script solves the common-node KCL and each triode's Koren current equation at 8192 equally spaced phases. Both triodes are assumed identical. The 10 kΩ load is AC-coupled; the 220 µF capacitor is treated as an ideal short at 1 kHz.

| Output | Required grid drive | H2–H10 THD | H2 | (V_{gk}) range | Current per triode | Max plate dissipation per triode |
|---:|---:|---:|---:|---:|---:|---:|
| 1.000 V RMS | 1.073 V RMS | 0.00621% | 0.0621 mV RMS | −4.016 to −3.823 V | 17.52–18.17 mA | 2.694 W |
| 5.000 V RMS | 5.365 V RMS | 0.03116% | 1.557 mV RMS | −4.405 to −3.443 V | 16.23–19.46 mA | 2.775 W |

The model predicts no positive-grid excursion. The 1 V result is below PERF-002's 0.01% limit with a 0.00379 percentage-point margin (37.9% of the limit). The 5 V result is below PERF-005's 0.1% limit with a 0.06884 percentage-point margin. These are output-stage-only model results; upstream distortion, tube-section mismatch, model error and parasitic effects are excluded. The 1 V THD margin is improved over the single-section candidate, but is not yet a system distortion budget.

## 5. Output impedance and response

For one section, let (g=g_m+1/r_p), and let (R_b=22\,\Omega) be its cathode ballast. With two identical sections in parallel and the 2.8 kΩ common cathode return:

[
Z_{stage}\approx\left(\frac{1}{R_k}+\frac{2g}{1+gR_b}\right)^{-1}
\approx59.26\,\Omega
]

For (C_{out}=220\,\mu F):
- (X_C(20\,Hz)=36.17\,\Omega).
- (|Z_{out}(20\,Hz)|\approx\sqrt{59.26^2+36.17^2}=69.43\,\Omega).
- Coupling high-pass corner into 10 kΩ is approximately 0.072 Hz.
- Coupling-only response loss is approximately −0.00023 dB at 10 Hz and −0.000057 dB at 20 Hz.
- At 20 kHz the capacitor reactance is approximately 0.036 Ω.

The first-order impedance estimate has substantial margin to PERF-007's 150 Ω limit, but omits relay/contact resistance, tube parameter frequency dependence, wiring, cable capacitance, and section mismatch.

## 6. Heater reference and DC-fault implications

The active cathode nodes are approximately +100 V DC. A heater midpoint near +96 V is a preliminary candidate. With a 6.3 V RMS heater waveform, the instantaneous heater-end peak relative to its midpoint is approximately 4.455 V. During normal operation the modelled cathode range is approximately 93.23–107.44 V, giving an estimated instantaneous heater-to-cathode envelope of about +7.2 V to −15.9 V for a +96 V midpoint. At startup with the cathode near 0 V, the heater-end maximum is approximately +100.5 V relative to cathode. These are within JJ's stated 200 V magnitude limit, but startup timing, heater reference faults, insulation and the unused section are not yet fully reviewed.

The 220 µF output capacitor stores approximately:

[
E=\tfrac12CV^2=\tfrac12(220\,\mu F)(100\,V)^2\approx1.10\,J
]

It normally blocks the +100 V output-node DC, but is not connector fault protection. A plate-to-cathode short can drive the cathode node toward B+; the capacitor voltage rating must therefore be selected from the final worst-case B+ and single-fault envelope, not merely the nominal 100 V node. Retain a normally-open fail-safe mute after the capacitor and independent DC monitoring. Analyze capacitor short/leakage, monitor failure, relay welding, power loss and single faults. Protective earth remains bonded.

## 7. Integration and limitations

- The common line/tone/recovery stage must supply approximately 5.365 V RMS to the ECC99 grids to produce 5 V RMS at the RCA connector into 10 kΩ.
- The output stage itself contributes approximately 0.00621% THD at the 1 V acceptance point. The upstream stages must therefore have a lower distortion allocation with margin; distortion cannot be presumed to cancel.
- This candidate uses all four ECC99 triode sections in stereo. It increases RCA B+ current from approximately 35.7 mA stereo (one section per channel) to approximately 71.4 mA stereo.
- It does not alter the approved requirements or select the overall PSU architecture.
- The second triode is no longer unused; both sections per tube are paralleled. Section mismatch and thermal coupling still require analysis.

## 8. Required verification

1. Validate ECC99 model curves over the selected operating and signal region, including section mismatch.
2. Run LTspice AC, transient/FFT and noise analyses with the model's capacitances, 220 µF capacitor model, ballast resistors, 10 kΩ load, cable capacitance and relay/contact resistance.
3. Sweep ECC99 section mismatch, tube spread, Rk/ballast tolerances and B+ variation; confirm no section exceeds 3.5 W.
4. Verify 20 Hz–20 kHz output impedance and 10 Hz–50 kHz response.
5. Measure 1 kHz THD at 1 V and 5 V and edge-frequency THD using the approved 10 Hz–200 kHz harmonic integration bandwidth.
6. Complete output DC fault, capacitor voltage rating, mute, heater-cathode, thermal and single-fault safety reviews.

The equations were evaluated with Python/NumPy/SciPy. The committed script is a reproducibility artifact and has not been separately executed from a clean checkout. No LTspice/SPICE run, physical measurement, safety review or hardware work is claimed.

## 9. G3 line-stage input-interface proposal — 2026-12-01

The original G4 screen did not define the ECC99 grid-return/grid-stopper network. For integrated G3/D-026/RCA analysis, the following **proposal assumptions** are now used:
- one common 1 MΩ grid-return resistor from the tied grid bus to the +96.41 V bias reference;
- one 1 kΩ grid stopper at each ECC99 grid, placed at the socket;
- the +96.41 V reference is treated as AC ground for this screen;
- additional grid-bus stray capacitance is 5 pF nominal / 15 pF stress.

These values are not approved requirements or decisions. The existing D-026 220 µF output coupling capacitor drives the ECC99 grid bus directly.

### ECC99 capacitance source correction

The primary integrated model uses the JJ ECC99 datasheet capacitances: Cg/k=5.8 pF and Cg/a=5.1 pF per section; Ca=0.91 pF for system I and 0.81 pF for system II. The third-party Koren library's Cgk=2.3 pF, Cga=2.2 pF and Cak=1.0 pF are retained only as model-sensitivity values; they are not substituted for the manufacturer data.

The calculated Q point (Ia=17.8458 mA, Vpk=149.671 V, Vgk=−3.919 V, gm=9.667 mS, rp=2.345 kΩ) is close to JJ's typical 150 V, −4 V, 18 mA, 9.5 mA/V and 2.3 kΩ point. This is a one-point comparison, not full curve validation.

Using the datasheet capacitances and proposed grid network, the standalone input impedance is approximately 997.6 kΩ at 1 kHz and 279.4 kΩ at 50 kHz. The integrated RCA model gives 69.42 Ω output impedance at 20 Hz and 59.25–59.26 Ω from 1 kHz to 20 kHz. Refer to `docs/G3_D026_ECC99_INTEGRATED_RCA_MNA_REV0_2.md` for the combined gain, response and feedback-stability screen.

No approval gate is closed by this interface proposal.

## 10. Nonlinear cascade and plate-dissipation source clarification — 2026-12-01

The integrated D-026/ECC99 quasi-static nonlinear cascade is recorded in `docs/G1_G4_D026_ECC99_NONLINEAR_CASCADE_REV0_1.md`. At 5 V RMS RCA output into 10 kΩ, it predicts:
- ECC99 grid-to-cathode range −4.405 to −3.443 V (no positive-grid interval in the model);
- current 16.230–19.463 mA per section;
- average/peak plate dissipation 2.665/2.775 W per section;
- average/peak dissipation in the common 2.8 kΩ cathode resistor 3.576/4.090 W.

Retain a 10 W resistor rating class as the minimum candidate starting point for the common cathode resistor, with actual thermal derating and chassis-temperature review before component release.

**Plate-dissipation source ambiguity:** accessible JJ-branded datasheet copies disagree: the R-Type copy lists Wa=3.5 W, while another copy lists Wa=5 W without a per-section qualifier. Secondary technical references interpret 3.5 W as the maximum for each section. For this engineering screen, 3.5 W/section is retained as the conservative working limit; this interpretation is not yet confirmed against a directly retrieved current JJ manufacturer PDF. The calculated average 2.665 W/section is below that working limit by 0.835 W (2.775 W instantaneous peak); the exact rating provenance remains open.

The direct nonlinear cascade predicts 0.003713% THD at 1 V RMS and 0.018646% at 5 V RMS. This remains a model result only; no SPICE, physical measurement or gate closure is claimed.

Accessible JJ-branded datasheet copies also differ slightly on system II anode-cathode capacitance (0.81 pF versus 0.91 pF). The integrated Rev 0.2 MNA uses 0.81 pF; replacing it with 0.91 pF changes the calculated 50 kHz input-impedance magnitude by less than 0.00005%.

## 11. Deterministic output-stage corner screen — 2026-12-01

Refer to `docs/G4_ECC99_OUTPUT_STAGE_CORNER_SCREEN_REV0_1.md` and `analysis/rca/ecc99_output_stage_corner_screen.py`.

With B+ ±5%, 2.8 kΩ common cathode resistor ±5%, 22 Ω ballast ±1%, 10 kΩ load ±1% and a fixed grid-reference assumption of 96.41 V ±1 V, the worst ECC99 THD is 0.006914% at 1 V and 0.034710% at 5 V. Adding nominal D-026 THD magnitudes without cancellation gives 0.009408% and 0.047341%, respectively. The 1 V total-system margin is only 5.9% of the limit before tube spread or D-026 corners.

Across the divider-tracking corner set, worst average plate dissipation is 3.0985 W/section and worst common-resistor average/peak power is 4.1435/4.7106 W. Retain the 10 W resistor rating class. A tightened candidate (1% common resistor and ±0.5 V reference) improves the conservative 1 V THD sum to 0.009207% and average plate dissipation to 2.9337 W/section, but is a proposal only.

No ECC99 tube spread, ageing, D-026 tolerance corners, bias-network source impedance/noise or physical measurement is included. G4 remains open.

## 12. Single-fault finding — current topology not accepted as robust — 2026-12-01

See `docs/G4_ECC99_SINGLE_FAULT_AND_ISOLATED_BRANCH_PROPOSAL_REV0_1.md`.

With one ECC99 section or its cathode path open, the remaining section rises to approximately 35.03 mA and 5.295 W plate dissipation. This exceeds the conservative 3.5 W/section working limit. Increasing the 22 Ω ballast sufficiently to protect the remaining section would raise normal output impedance to approximately 620 Ω, violating PERF-007.

A plate-to-cathode short gives a first-order current estimate of 88.59 mA and approximately 21.97 W in the common 2.8 kΩ cathode resistor, before actual PSU source impedance and the healthy section's contribution are included. Per-channel/per-section high-voltage DC fault protection is required.

A proposed alternative uses independent 5.6 kΩ cathode resistors and separate 22 Ω / 470 µF AC-coupled output branches. It preserves modeled normal THD (0.006187% at 1 V, 0.031062% at 5 V) and gives approximately 120.4 Ω output impedance at 20 Hz with one branch unavailable, while preventing the remaining section from taking double current. This is a proposal only; it does not solve plate-short, output-capacitor-short, bias-reference or grid-return faults.

**Disposition:** do not carry the existing common-cathode parallel topology forward as single-fault robust. Evaluate the independent-branch proposal, design per-section B+ protection and output DC protection, and complete the bias-reference fault analysis. G4 remains open; no construction or operation authorization is implied.
