# G1 Active ECC88 Differential XLR — Proposed DC and Signal-Level Design Screen

**Created:** 2026-11-30T09:16:50+02:00
**Revision:** 0.2 (operating-point correction 2026-11-30T09:46:00+02:00)  
**Status:** Preliminary analytical proposal; operating-point arithmetic corrected, no schematic, tube operating point, rail or architecture approved  
**Gate:** G1 OPEN  
**Requirements:** SYS-002, OUT-002, OUT-006, OUT-007, OUT-009, OUT-010, PERF-001, PERF-002–005, PERF-007, PSU-001/002, SAFE-001–004  
**Model:** `simulation/models/JJ_Triodes_Koren.lib`, JJ-E88CC subcircuit; Koren DC equation  
**Primary source:** JJ Electronic, E88CC datasheet, https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf

## 1. Purpose and status

This note advances the active ECC88 XLR candidate from generic architecture to a numerical DC and signal-level screen. The proposal is deliberately simple enough to calculate:
- one ECC88 dual triode as a long-tailed differential pair;
- one ECC88 dual triode as two cathode-follower output legs;
- nominal 180 V B+ for both sections;
- direct coupling from the differential-pair plates to the follower grids;
- output coupling capacitors to keep the approximately 100 V follower cathode DC off the XLR connector.

The differential-pair tail is represented by an **ideal 16.23 mA current sink** for this operating-point calculation. That is a mathematical boundary condition, not a selected component or completed bias circuit. A real tube CCS, semiconductor bias device, or negative-rail resistor implementation must be compared. The tail-source device, compliance, startup, fault state and supply are not designed here.

The candidate is not approved. The PSU architecture remains unknown and separate; the 180 V rail is a provisional subsystem operating assumption only.

## 2. JJ E88CC limits and model caveat

JJ's current E88CC datasheet states:
- heater: 6.3 V, 300 mA;
- typical point: 90 V, −1.3 V, 15 mA, gm 12.5 mA/V, rp 2.6 kΩ, μ 33;
- maximum anode voltage: 220 V (250 V only under the datasheet's stated reduced-dissipation condition);
- maximum anode dissipation: 1.5 W per triode;
- maximum cathode current: 20 mA;
- heater-to-cathode limits: cathode positive relative to heater +120 V; heater positive relative to cathode 60 V.

The project's Koren model at the JJ typical point predicts 13.226 mA, gm 11.443 mA/V, rp 3.067 kΩ and μ 35.10. This is a material mismatch. The operating points below are therefore **model-based candidate estimates**, not guaranteed JJ production values or curve-validated predictions. The manufacturer's plate and transfer curves are published in the datasheet, but have not yet been digitized numerically.

## 3. Proposed topology and calculation assumptions

### 3.1 Differential voltage stage

Per channel:
- B+ = 180 V (assumed candidate rail).
- Two matched ECC88 triode sections, one per phase.
- Plate resistor each = 10.0 kΩ to 180 V.
- Both grids have 0 V DC reference.
- Shared cathodes return to an ideal 16.23 mA tail current sink.
- Differential-pair outputs are taken from the two plates.
- Nominally equal 1% plate resistors are assumed for this arithmetic.

The ideal tail-current assumption sets 8.1136 mA per triode at the symmetrical operating point. The Koren equation then solves the cathode voltage and plate voltage self-consistently.

### 3.2 Output followers

Per channel:
- Two ECC88 cathode followers, one per XLR leg.
- B+ = 180 V.
- Each follower grid is direct-coupled to one differential-pair plate.
- Each cathode has 10.0 kΩ to signal reference.
- Each cathode is AC-coupled to its XLR output through a provisional 470 µF capacitor.
- A high-value output DC return is required after each capacitor; 1 MΩ per leg is used only for the half-circuit loading estimate.
- Differential acceptance load: 10.0 kΩ between XLR pins 2 and 3.

No output series isolation resistor, relay contact resistance, cable capacitance, grid stopper, grid-leak fault, or output DC-fault circuit is included. Capacitor voltage rating and fault protection remain open.

### 3.3 Balanced load half-circuit

For ideal symmetrical odd-mode operation, the 10 kΩ differential load corresponds to 5 kΩ per leg to the virtual symmetry plane. The 1 MΩ output DC return in parallel changes this to approximately 4.975 kΩ. It is not equivalent to placing two 5 kΩ resistors from the physical outputs to chassis in the full circuit.

## 4. Differential-pair DC operating point

Koren-model solution at the assumed 180 V rail:

| Quantity | Per triode |
|---|---:|
| Anode current | 8.1136 mA |
| Plate voltage | 98.864 V |
| Common cathode voltage | 1.9708 V |
| Grid-to-cathode voltage | −1.9708 V |
| Anode-to-cathode voltage | 96.8932 V |
| Plate dissipation | 0.7862 W |
| Local gm | 10.001 mA/V |
| Local rp | 3.424 kΩ |
| Local μ | 34.24 |

Additional passive stresses:
- Each 10 kΩ plate resistor drops 81.136 V and dissipates approximately 0.658 W.
- The ideal tail current is 16.227 mA per channel.
- A physical tail device must support this current with adequate compliance while preserving the operating point over mains, tube and temperature variation.

The calculated triode plate dissipation is approximately 52.4% of JJ's 1.5 W per-section limit. Cathode current is approximately 40.6% of the 20 mA limit. These are nominal model margins only; no tolerance or tube-spread guarantee is implied.

## 5. Output-follower DC operating point

With each follower grid at the differential-pair plate voltage (98.864 V DC), B+ = 180 V and cathode resistor = 10.0 kΩ, the Koren solution is:

| Quantity | Per follower |
|---|---:|
| Anode current | 10.0161 mA |
| Grid voltage | 98.864 V |
| Cathode voltage | 100.161 V |
| Grid-to-cathode voltage | −1.297 V |
| Anode voltage | 79.839 V |
| Anode-to-cathode voltage | 79.839 V |
| Plate dissipation | 0.7997 W |
| Cathode-resistor dissipation | 1.003 W |
| Local gm | 10.887 mA/V |
| Local rp | 3.213 kΩ |

The follower is within the stated JJ nominal plate-voltage, cathode-current and dissipation limits in this model. The cathode resistor dissipates approximately 1.00 W nominally; a 2 W or higher component class is only a preliminary thermal starting point, not a finalized selection. Actual ambient temperature, enclosure ventilation and resistor derating must be reviewed.

## 6. Small-signal gain and 5 V RMS headroom screen

At the differential-pair operating point:

\[
R_{a,eff}=10\,k\Omega\parallel3.424\,k\Omega=2.551\,k\Omega
\]

For an ideal high-impedance tail current source, differential input to either one plate has approximate gain:

\[
A_{v,plate,leg}\approx\frac{g_mR_{a,eff}}{2}=12.75\;V/V
\]

The model's exact rounded calculation is approximately 12.75 V/V. The pair's differential plate-to-plate gain is approximately 25.51 V/V.

For the cathode follower loaded by the 4.975 kΩ odd-mode equivalent load:

\[
R_{K,eff}=10\,k\Omega\parallel4.975\,k\Omega
\]

\[
A_{v,CF}\approx\frac{g_mR_{K,eff}}{g_mR_{K,eff}+1+R_{K,eff}/r_p}
\approx0.947
\]

Thus the first-order differential closed-chain voltage gain is approximately:

\[
A_{v,diff}\approx25.51(0.947)=24.15\;V/V
\]

At 5.00 V RMS differential output:
- each XLR leg is 2.50 V RMS;
- each leg is 3.536 V peak;
- the differential pair must deliver approximately 2.64 V RMS / 3.73 V peak at each follower grid;
- required differential-pair input is approximately 0.207 V RMS differential;
- the follower cathode swings approximately ±3.536 V peak around 100.16 V DC;
- follower anode-to-cathode voltage remains approximately 79.84 V DC ±3.54 V peak.

This is a small-signal headroom estimate, not a nonlinear THD result. It does not include grid current, waveform curvature, clipping recovery, mismatch, coupling capacitor charge shift or the preceding source stage's actual impedance and level.

## 7. Output impedance and coupling capacitor

The Koren local small-signal follower output resistance before the coupling capacitor is approximated by:

\[
R_{out,leg}\approx\left(g_m+\frac{1}{r_p}+\frac{1}{R_K}\right)^{-1}
\approx88.5\;\Omega
\]

Two symmetrical legs therefore give approximately 177 Ω differential before output coupling capacitors and wiring. This is a model-based first-order value, not a measured or validated impedance.

For 470 µF per leg at 20 Hz:

\[
X_C=\frac{1}{2\pi fC}=16.93\;\Omega
\]

The approximate per-leg magnitude, including the series coupling capacitor, is:

\[
|Z_{out,leg}|\approx\sqrt{88.5^2+16.93^2}=90.1\;\Omega
\]

The corresponding differential estimate is approximately 180 Ω at 20 Hz, approaching 177 Ω at higher frequencies. Thus:
- if PERF-007 is interpreted per leg, the preliminary estimate is below 150 Ω;
- if PERF-007 is interpreted differentially between pins 2 and 3, it exceeds 150 Ω before any output series resistor or relay resistance.

The approved project definition remains unresolved. Do not select or claim compliance from either interpretation. Feedback, a different follower bias, or another output topology may be required.

The 470 µF / 5 kΩ half-circuit pole is approximately 0.068 Hz, with negligible ideal single-pole amplitude loss at 20 Hz. This does not account for electrolytic ESR/ESL, tolerance, aging, leakage, dielectric absorption, DC-fault stress or the real output impedance network.

## 8. B+ and heater load screen

Per channel:
- differential pair: 16.227 mA from the 180 V rail;
- two followers: 20.032 mA;
- total XLR-stage B+ current: approximately 36.259 mA.

Stereo:
- total 180 V rail current: approximately 72.52 mA;
- tube-load DC power: approximately 13.05 W.

These are tube-load DC estimates only. They are not transformer VA or a PSU design. Filter losses, rectifier losses, regulation, startup and all other system rails remain excluded.

Two E88CC tubes per channel means four tubes stereo:

\[
I_H=4(0.300)=1.20\;A\quad @\ 6.3\;V
\]

\[
P_H=7.56\;VA
\]

This excludes any additional tube used as a physical tail-current source. A tube CCS would increase the heater and B+ budget; a semiconductor CCS would need to be reviewed against the system's tube-based signal-path requirement and safety/fault rules.

## 9. Heater-to-cathode reference optimization

The calculated cathode DC levels are approximately:
- differential-pair cathodes: 1.97 V;
- output-follower cathodes: 100.16 V.

JJ's asymmetric limits are:
- cathode positive relative to heater: maximum +120 V;
- heater positive relative to cathode: maximum +60 V.

Let the common heater reference be (V_H). Nominal margins are:

\[
M_{input}=60-(V_H-1.97)=61.97-V_H
\]

\[
M_{follower}=120-(100.16-V_H)=19.84+V_H
\]

Equating the two margins gives:

\[
V_H\approx21.07\;V
\]

At this nominal elevation, both calculated polarities have approximately 40.9 V of margin to the respective JJ limit. A +21 V heater reference is therefore a promising common reference for the two cathode-voltage domains in this candidate.

This is only a static arithmetic optimization. The heater reference supply, winding isolation, startup/shutdown trajectory, open-reference fault, heater-to-cathode leakage, ripple and tolerance must be designed and reviewed. Do not implement the reference from this calculation alone.

**Superseding startup/AC calculation:** the static +21.07 V optimum above does not include the 6.3 V RMS AC heater waveform or the cathode-at-0-V startup condition. The subsequent [startup-inclusive H-K screen](G1_ACTIVE_ECC88_XLR_HEATER_REFERENCE_STARTUP_SCREEN_REV0_1.md) derives a provisional feasible common-reference interval of −11.85 V to +55.55 V and a maximin target of approximately +21.85 V DC, with approximately 33.70 V nominal margin to each polarity limit when the heater waveform is balanced about its midpoint. This remains an analytical proposal, not a selected heater reference or winding.

## 10. Balance, common-mode and feedback issues

The differential pair needs a high-output-impedance tail source and matched plate loads to achieve good single-ended-to-differential conversion and common-mode rejection. The ideal tail source used for the DC and gain calculations has infinite small-signal output resistance; no real implementation has been chosen.

The active output stage's nominal differential output impedance is above 150 Ω. If PERF-007 is differential, the minimum scalar feedback factor required from the 177–180 Ω estimate is roughly:

\[
T\geq\frac{180}{150}-1\approx0.20
\]

This is only a first-order target. It is not a feedback resistor calculation and says nothing about phase margin. Feedback around both output legs must be defined as a true differential loop and assessed for symmetry, common-mode stability, output capacitance, startup, overload recovery and tube spread.

No CMRR, THD, noise, crosstalk or frequency-response compliance result is available from this DC/small-signal screen.

## 11. Options and engineering judgment

| Option | Benefit | Cost / unresolved issue |
|---|---|---|
| Ideal/current-source tail differential pair (this calculation) | Best theoretical balance and differential gain | Real tail device, compliance and failure behavior not designed |
| Resistor tail to negative rail | Simple tube-only implementation | Requires a negative rail; finite tail impedance degrades CMRR |
| Tube CCS tail | Keeps active bias element thermionic | Adds tube section, heater/B+ load and another operating point |
| Semiconductor CCS tail | Compact, high output resistance | Must be assessed against the approved signal-path and fault requirements |
| Add global differential feedback | Can reduce differential output impedance and distortion | Loop stability and overload recovery unproven |

The current candidate is worth carrying forward, but the output-impedance interpretation and tail-source implementation are real design blockers. The LL1970 candidate remains in parallel; this note does not select the active topology.

## 12. Required verification before any selection

1. Digitize JJ E88CC transfer and plate curves and calculate model residuals at the proposed LTP and follower operating regions.
2. Build the complete schematic including real tail source, bias/reference network, output capacitors, DC returns, relays, mute and output DC protection.
3. Recalculate both channels at tube parameter extremes, component tolerances and high/low mains.
4. Perform nonlinear transient/FFT at 20 Hz, 1 kHz and 20 kHz, with the approved 10 Hz–200 kHz harmonic integration; separately assess 1 kHz THD+N at 22 Hz–22 kHz.
5. Calculate differential and per-leg output impedance versus frequency, including coupling capacitors, relay/contact resistance and defined cable capacitance.
6. Calculate amplitude/phase mismatch, CMRR, common-mode voltage and noise.
7. Analyze feedback return ratio, gain/phase margins, startup, clipping recovery and open/short/fault behavior.
8. Verify heater-to-cathode limits over all startup, shutdown and single-fault cases.
9. Preserve schematic, netlist, exact model source, simulator version, directives, logs, raw data, plots and scripts if LTspice is run.

No LTspice run, numerical JJ curve digitization, physical measurement or safety review is claimed in this revision.

## 13. Safety

B+ and stored energy are potentially lethal. No energized work or construction is implied. Hardware work requires a competent person, appropriately rated equipment, safe discharge procedure and voltage verification. Bleeders do not prove capacitors are discharged. Protective earth must remain bonded. Heater elevation, output coupling and DC protection require single-fault analysis; neither the coupling capacitors nor a mute relay alone constitute a complete safety case.

**Engineering disposition:** candidate calculations completed for an ideal-tail-source version. Tail-source hardware, output impedance definition, full circuit, model validation and verification remain open. No design decision is approved; G1 remains OPEN.
