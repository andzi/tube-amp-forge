# G1 Active ECC88 Differential XLR — Model and Headroom Screening

**Created:** 2026-11-30T09:13:20+02:00  
**Status:** Preliminary datasheet/model screening; no operating point, schematic or architecture approved  
**Gate:** G1 OPEN  
**Related:** `docs/G1_XLR_DIFFERENTIAL_DRIVER_CALCULATIONS_REV0_1.md`, `docs/G4_OUTPUT_STAGE_COMPARISON.md`, `simulation/models/JJ_Triodes_Koren.lib`

## 1. Objective and confirmed conditions

Screen the active ECC88 differential XLR candidate against the actual JJ E88CC datasheet and quantify the minimum output-leg swing/current. The architecture remains a proposal:
- one ECC88 dual triode as a differential voltage stage;
- one ECC88 dual triode as two cathode-follower output legs;
- both XLR legs actively tube-driven and equal/opposite.

Approved output test condition:
- 5.00 V RMS differential between pins 2 and 3;
- 10.0 kΩ differential load;
- 1 kHz maximum-output test;
- THD ≤0.1% for the XLR maximum-output test.
- PERF-007 is ≤150 Ω from 20 Hz–20 kHz; its XLR per-leg versus differential convention remains unresolved.

## 2. JJ E88CC datasheet typical point and limits

JJ Electronic E88CC datasheet:
https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf

Typical point:
- Ua = 90 V;
- Ug = −1.3 V;
- Ia = 15 mA;
- gm = 12.5 mA/V;
- rp = 2.6 kΩ;
- μ = 33;
- heater: 6.3 V, 300 mA.

Relevant limiting values include:
- anode voltage Ua = 220 V;
- anode dissipation WaR = 1.5 W;
- cathode current Ik = 20 mA;
- grid dissipation Wg1R = 0.03 W;
- heater-cathode limits are asymmetric: +120 V and −60 V as specified by JJ (pin/cathode polarity conventions must be retained from the datasheet).

The datasheet also lists 250 V as a conditional anode-voltage limit for plate dissipation below 0.8 W; this does not override the 220 V general Ua limit in all operating conditions. Actual design must follow the full datasheet conditions, not a single headline voltage.

## 3. Koren model discrepancy at the E88CC typical point

The project's third-party JJ-E88CC Koren model was evaluated analytically at 90 V plate-to-cathode and −1.3 V grid-to-cathode.

| Parameter | JJ datasheet typical | Koren model | Difference |
|---|---:|---:|---:|
| Ia | 15.000 mA | 13.226 mA | −11.83% |
| gm | 12.500 mA/V | 11.443 mA/V | −8.46% |
| rp | 2.600 kΩ | 3.067 kΩ | +17.97% |
| μ | 33 | 35.10 | +6.36% |

This is a material mismatch for output impedance, differential balance and feedback calculations. The Koren model is not suitable for asserting exact E88CC output impedance or THD without further curve validation. The typical-point values themselves are also not guaranteed production minima/maxima.

## 4. Required balanced output swing and current

For 5.00 V RMS differential into 10.0 kΩ, symmetrical operation requires:

\[
V_{leg}=\pm2.50\;V_{RMS}
\]

\[
V_{leg,pk}=2.50\sqrt{2}=3.536\;V
\]

The differential current is 0.500 mA RMS / 0.707 mA peak. In the ideal odd-mode half-circuit, each output leg sees 5.0 kΩ to the virtual symmetry plane and carries 0.500 mA RMS / 0.707 mA peak.

The output follower must maintain at least ±3.536 V peak linear output swing around its quiescent output voltage while supplying the required current. This does not yet include:
- output series resistors and relay/contact resistance;
- coupling capacitor impedance at 20 Hz;
- common-mode load and cable capacitance;
- tube variation, temperature and ageing;
- margin for THD and clipping recovery.

The required load current is small relative to the 15 mA JJ typical operating current, but that does not prove voltage linearity or distortion performance.

## 5. Small-signal output-impedance screen

Using the JJ typical gm:

\[
r_{out,leg}\approx\frac{1}{g_m}=80.0\;\Omega
\]

\[
r_{out,diff}\approx160.0\;\Omega
\]

Using the model's lower gm at the same nominal point:

\[
r_{out,leg,model}\approx\frac{1}{11.443\;mS}=87.39\;\Omega
\]

\[
r_{out,diff,model}\approx174.8\;\Omega
\]

For a hypothetical 150 Ω differential limit, a scalar feedback screen gives:
- datasheet-typical estimate: T ≥ 0.0667;
- Koren-model estimate: T ≥ 0.165.

These are not real loop-gain requirements until the topology, source impedances, feedback sensing and impedance measurement convention are defined. The 1/gm estimate ignores finite cathode load, grid-drive source impedance, coupling components, frequency, feedback and wiring.

## 6. Heater-cathode and operating-point constraints

The E88CC heater-cathode limits are asymmetric (+120 V / −60 V in JJ's datasheet convention). A balanced differential stage and its two output followers can operate at different cathode common-mode voltages. The heater reference must be checked separately for each triode section and both supply/startup polarities. A generic 80 V heater reference cannot be assumed safe without the final DC circuit, startup/shutdown trajectory, loss-of-reference case and open-heater/single-fault analysis.

Each triode must remain within its actual anode voltage, anode dissipation, cathode current, grid dissipation and heater-cathode limits at:
- no signal and maximum signal;
- high and low mains;
- tube parameter extremes;
- startup, shutdown and loss of any elevated reference;
- output short and open load;
- a failed coupling or feedback component.

The present candidate has no selected tail-current source, plate loads, cathode resistors, grid-bias network, heater reference or B+ rail. Therefore a valid DC operating point and plate-dissipation calculation cannot yet be produced without inventing a circuit.

## 7. Engineering disposition

The active ECC88 architecture remains a viable candidate, but its previous 80 Ω per-leg estimate is a typical-point screen, not a verified circuit value. The Koren model discrepancy raises the differential estimate to approximately 175 Ω if its local gm is used; because that model itself is not validated, neither estimate should be used for a compliance claim.

The next design input required is the actual active differential schematic (or permission to propose a complete topology). Then calculate both triodes' DC operating points, output follower bias and swing, common-mode, per-leg and differential output impedance, CMRR, THD, noise, heater-cathode stress and feedback stability. Keep the LL1970 candidate in parallel for a like-for-like comparison.

## 8. Safety and evidence

B+ and stored energy are potentially lethal. No energized work is implied. Any hardware testing requires competent personnel, suitable rated equipment, safe discharge procedure and voltage verification. Bleeders do not prove capacitors are discharged. Protective earth must remain bonded.

**Evidence classification:** manufacturer datasheet facts and analytical evaluation of the existing Koren equation plus ideal balanced-load arithmetic. No numerical datasheet curve digitization, SPICE simulation, physical measurement, safety review, operating-point closure, architecture approval or G1 closure is claimed.
