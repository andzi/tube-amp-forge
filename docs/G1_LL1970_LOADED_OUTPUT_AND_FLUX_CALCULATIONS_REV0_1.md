# G1 LL1970 loaded-output, winding-loss and flux calculations — revision 0.1

**Created:** 2026-11-30T09:12:43+02:00  
**Status:** Analytical transformer screening; candidate only; no transformer or feedback circuit approved  
**Gate:** G1 OPEN  
**Primary source:** Lundahl LL1970 datasheet R240315 PL, https://www.lundahltransformers.com/wp-content/uploads/datasheets/1970.pdf  
**Related:** `docs/G1_XLR_DIFFERENTIAL_DRIVER_CALCULATIONS_REV0_1.md`, `docs/G4_OUTPUT_STAGE_COMPARISON.md`

## 1. Objective and confirmed inputs

Quantify the LL1970 candidate at the approved XLR test condition without inventing a push-pull tube circuit or feedback network.

Confirmed test condition:
- Differential output: 5.00 V RMS between XLR pins 2 and 3.
- Differential load: 10.0 kΩ.
- Frequency for maximum-output/THD test: 1 kHz.
- XLR output must be true-balanced.
- Output active devices must be vacuum tubes.
- Global feedback is permitted, not mandatory.
- PERF-007 output impedance limit is ≤150 Ω from 20 Hz–20 kHz; XLR per-leg versus differential interpretation remains unresolved.

Lundahl datasheet values:
- Winding ratios: 5.5 + 5.5 : 1 + 1 + 0.5.
- Primary DCR: 660 Ω per primary half.
- Secondary DCR: 18 Ω per secondary winding.
- Tertiary feedback winding DCR: 55 Ω.
- Maximum input before saturation with primaries in series: 90 V RMS at 50 Hz; corresponding output 16 V RMS.
- Datasheet revision: R240315 PL.

## 2. Differential output and reflected load

The two 1-ratio secondary windings are connected in series for the balanced output. The overall primary-to-differential-secondary ratio is:

\[
n=\frac{5.5+5.5}{1+1}=5.5:1
\]

For an ideal transformer at 5.00 V RMS differential output:

\[
V_{P,total}=5.00(5.5)=27.50\;V_{RMS}
\]

Each symmetrical primary half therefore carries:

\[
V_{P,half}=13.75\;V_{RMS}=19.45\;V_{peak}
\]

The 10 kΩ differential load reflected to the complete series primary is:

\[
R_{P,total}=10,000(5.5)^2=302.5\;k\Omega
\]

Under symmetrical push-pull operation, each primary half sees approximately:

\[
R_{P,half}=151.25\;k\Omega
\]

This is an odd-mode equivalent. It does not imply that either primary half is connected to ground in the physical circuit.

The differential load current is 0.500 mA RMS / 0.707 mA peak. The ideal reflected primary current is:

\[
I_{P,half}=\frac{0.500\;mA}{5.5}=90.91\;\mu A_{RMS}
\]

The current requirement is small; the critical driver questions are voltage swing, operating point, linearity, balance and feedback stability.

## 3. Winding-DCR loss and output correction

With both 18 Ω secondary windings in series, total secondary DCR is 36 Ω. Treating the transformer as an ideal ratio with series secondary resistance, the resistive divider into 10 kΩ is:

\[
A_{DCR}=\frac{10,000}{10,000+36}=0.996413
\]

\[
20\log_{10}(A_{DCR})=-0.03121\;dB
\]

If the ideal-ratio source would produce 5.000 V RMS unloaded, this simplified DCR-only model predicts 4.9821 V RMS at the connector. To obtain 5.000 V RMS at the connector, the idealized secondary source must be 5.0180 V RMS, corresponding to 27.599 V RMS across the complete primary under the ideal turns ratio.

At the nominal 5 V connector condition:
- Secondary copper loss: \((0.5\;mA)^2(36\;\Omega)=9.00\;\mu W\).
- Reflected primary current per half: 90.91 µA RMS.
- Total primary copper loss: \(2(90.91\;\mu A)^2(660\;\Omega)=10.91\;\mu W\).

These very small DCR losses show that winding resistance is not the dominant loss term at this load. They do **not** estimate core loss, leakage-inductance response, magnetizing current, winding capacitance, insertion loss or distortion.

## 4. Frequency/flux screen

The datasheet's stated saturation reference is 90 V RMS with primaries in series at 50 Hz. A constant-flux V/f extrapolation gives:

\[
V_{P,max}(f)\approx90\frac{f}{50}
\]

| Frequency | Extrapolated primary RMS level |
|---:|---:|
| 10 Hz | 18 V |
| 20 Hz | 36 V |
| 50 Hz | 90 V |
| 1 kHz | 1,800 V (mathematical V/f extrapolation only; not an operating recommendation) |

For a 1.00 V RMS differential output, the ideal primary signal is 5.50 V RMS total. It is:
- 30.6% of the 10 Hz V/f screen;
- 15.3% of the 20 Hz V/f screen;
- 6.1% of the 50 Hz reference.

This suggests that the nominal 1 V frequency-response test level is not close to the datasheet's stated 50 Hz flux limit under a simple constant-flux approximation. It does not prove 10 Hz/20 Hz THD or frequency response. The extrapolation below 50 Hz is not a manufacturer guarantee and ignores waveform, DC imbalance, load, temperature, core tolerance and distortion criterion.

The 5 V RMS maximum-output requirement is at 1 kHz. At that frequency, the 27.5 V RMS primary requirement is far below the constant-V/f extrapolation, so core flux is not expected to be the limiting mechanism at 1 kHz. This remains a screening conclusion, not a measured result.

## 5. Tertiary feedback winding: what is and is not known

The tertiary winding has a 0.5 ratio relative to one 5.5-ratio primary half. With the two 1-ratio secondaries in series, the ideal tertiary-to-differential-output ratio is:

\[
\frac{V_{FB}}{V_{OUT,diff}}=\frac{0.5}{1+1}=0.25
\]

At 5.00 V RMS differential output, the ideal tertiary voltage is 1.25 V RMS. Its 55 Ω DCR is known.

The manufacturer drawing identifies the tertiary winding for feedback, but the transformer datasheet does not specify the external feedback resistor network, summing node, driver-stage open-loop gain, phase compensation or closed-loop gain. Therefore:
- no feedback resistor value can be selected from the transformer datasheet alone;
- the earlier scalar loop-gain requirement is only a target for a future circuit model;
- winding polarity must follow the manufacturer's drawing and be verified in the complete schematic before energization;
- the complete loop must be analyzed for gain/phase margin, transformer poles/zeros, tube spread, load and cable capacitance, clipping recovery and startup.

For the first-order open-loop output-impedance estimate of approximately 251.6 Ω differential, a purely scalar model would require:

\[
T\geq\frac{251.6}{150}-1=0.677
\]

This is conditional on interpreting PERF-007 as a differential limit. If the limit is per leg, the required loop gain is different. Neither interpretation is approved or resolved here.

## 6. Missing circuit data that blocks a complete feedback calculation

The LL1970 datasheet gives the transformer connection, but not a complete ECC88 push-pull amplifier circuit. The following must be specified before a defensible circuit-level feedback calculation:
- ECC88 operating class and per-triode DC current;
- anode/cathode DC voltages and individual plate dissipation;
- grid-bias and phase-drive network;
- driver-stage differential gain and source impedance;
- cathode degeneration or local feedback;
- feedback summing node and exact resistor/capacitor network;
- coupling/bypass components and their poles;
- B+ source impedance and decoupling;
- output load, cable capacitance and mode relay parasitics.

The 270 V B+ label in the Lundahl drawing is a supply label for the example application, not an instruction to place 270 V directly across an ECC88 anode-cathode path. A complete bias circuit is required to calculate actual tube stress.

## 7. Engineering disposition and next verification

The LL1970 is electrically plausible at the project's 5 V RMS / 10 kΩ / 1 kHz test condition from a winding-ratio, current and simple V/f standpoint. Its output winding DCR contributes only about 0.031 dB loss in the simplified model. This does not establish PERF-001 response, PERF-005 THD, PERF-007 output impedance, CMRR, noise, or stability.

Next:
1. Obtain the actual ECC88 push-pull driver schematic and all component values intended for this transformer.
2. Build its DC operating-point and AC small-signal model, including the actual LL1970 winding ratios, DCR and any available parasitic data.
3. Derive the feedback network from that circuit, then evaluate open-loop/closed-loop gain and output impedance, return ratio, phase margin and overload recovery.
4. If Lundahl cannot provide magnetizing inductance, leakage inductance and winding capacitances, preserve those as unknowns and use bounded analysis; do not substitute an ideal transformer for a frequency-response or THD proof.
5. Compare against the active ECC88 differential candidate using the same output/load/frequency requirements and a validated tube model.

**No transformer or feedback network is approved. G1 remains OPEN.**

## 8. Safety

The 270 V B+ example and stored-energy capacitors are potentially lethal. No energized work is implied. Any hardware testing requires competent personnel, suitable rated equipment, safe discharge procedure and voltage verification. Bleeders do not prove capacitors are discharged. Protective earth must remain bonded. The transformer isolation ratings are not a product-safety working-voltage or certification determination.

**Evidence classification:** manufacturer datasheet facts and analytical winding/load/DCR/V-f calculations. No SPICE simulation, transformer measurement, physical measurement, safety review or design approval is claimed.
