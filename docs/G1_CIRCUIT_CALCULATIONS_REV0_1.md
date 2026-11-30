# G1 Circuit Calculations — Preliminary Quantitative Pass

**Revision:** 0.1  
**Recorded:** 2026-11-30T02:06:03+02:00 (Europe/Vilnius)  
**Status:** Analytical calculations on existing candidate circuits; not approved or frozen  
**Gate:** G1 OPEN  
**Authority:** `docs/FINAL_REQUIREMENTS.md` revision 0.4; approved decisions remain unchanged  
**Evidence class:** Hand/analytical calculations using repository operating points, Koren-model local parameters and manufacturer data. No SPICE run, physical measurement or safety review is claimed.

## 1. Objective and scope

This note advances actual numerical calculations from the current controlled candidate circuits. It does not invent missing tone-network values, transformer winding data or rail topology. The key distinction is between:
- quantities calculable from the existing candidate circuit and stated assumptions;
- first-order estimates requiring circuit simulation;
- blockers for which the repository does not yet contain enough circuit information.

Affected requirements: PERF-001 through PERF-007, PERF-011, OUT-001/002/006/009/010, PSU-001/002, SAFE-001 through SAFE-004, EMC-001.

## 2. Loaded ECC83S line-stage and headroom calculation

### 2.1 Circuit basis

The controlled LTspice-compatible netlist `simulation/line_stage/ecc83_line_stage_candidate.cir` contains:
- 250 V B+;
- ECC83S common-cathode stage: 47 kΩ plate resistor, 2.26 kΩ unbypassed cathode resistor;
- 22 µF interstage coupling capacitor;
- ECC83S cathode follower: 80 V grid reference, 40.2 kΩ cathode resistor;
- 22 µF output coupling capacitor;
- 90 Ω source model at the gain-stage input;
- 50 kΩ, 100 kΩ and 1 MΩ follower-load sweep.

The netlist excludes the volume T-pad, passive tone network, DIRECT/reference pad and dedicated RCA/XLR output stages. It has not been run in LTspice.

Existing analytical operating point per channel:
- Gain triode: (I_a=0.829\,mA), (V_a=211.05\,V), (V_k=1.873\,V), (V_{ak}=209.18\,V), (P_a=0.173\,W), (g_m=1.428\,mS), (r_p=66.77\,k\Omega).
- Follower: (I_a=2.009\,mA), (V_k=80.765\,V), (V_{gk}=-0.765\,V), (V_{ak}=169.235\,V), (P_a=0.340\,W), (g_m=1.999\,mS), estimated (R_o=500\,\Omega).
- Gain-stage voltage gain: +22.274 dB = 12.993 V/V.
- Follower gain into 50 kΩ: −0.279 dB = 0.96839 V/V.

### 2.2 Internal signal levels at 2.1 V RMS LINE input

Use the current candidate maximum-volume attenuation of 6.02 dB and tone-flat insertion loss of 6.00 dB. The voltage ratio of each is approximately 0.5.

[
V_{g1}=2.1\times10^{-6.02/20}\times10^{-6/20}
=0.5263\,V_{RMS}
]

At maximum tone boost, model the network as approximately 0 dB absolute insertion (about 6 dB above its flat setting):

[
V_{g1,boost}\approx2.1\times0.5=1.050\,V_{RMS}
]

Using the 12.993 V/V gain-triode estimate:

| Condition | ECC83S gain-grid signal | Gain-stage plate signal (approx.) |
|---|---:|---:|
| 2.1 V input, tone flat | 0.526 V RMS / 0.744 V peak | 6.84 V RMS / 9.67 V peak |
| 2.1 V input, +6 dB tone boost | 1.050 V RMS / 1.485 V peak | 13.64 V RMS / 19.29 V peak |

The gain-triode grid is biased at approximately −1.873 V relative to its cathode. At the +6 dB boost screening point, the positive grid excursion leaves a first-order minimum (V_{gk}) of approximately −0.388 V. The grid remains negative in this idealized sine calculation, but the margin is not large enough to infer low THD. Koren-model nonlinear transient analysis and tube-curve checks are required.

The estimated gain-stage plate voltage at the +6 dB boost screen is approximately 211.05 V ±19.29 V, or 191.8–230.3 V, before accounting for nonlinear waveform asymmetry and cathode movement. This is well away from the nominal 250 V rail in a static voltage-headroom sense; it does not prove distortion compliance.

### 2.3 Cathode-follower grid-to-cathode headroom

A cathode follower tracks its grid. Therefore its grid signal must **not** be compared directly with the −0.765 V DC bias to infer grid-current onset. The relevant AC quantity is the residual grid-to-cathode signal:

[
v_{gk,ac}=v_{g,ac}(1-A_v)
]

For a first-order load estimate, derive the follower's unloaded gain from the reported 50 kΩ loaded gain and 500 Ω output resistance:

[
A_{v0}=0.96839\left(1+\frac{500}{50,000}\right)=0.97807
]

Then calculate loaded gain and residual (V_{gk}) for the stated loads:

| Follower load | Estimated (A_v) | (1-A_v) | (V_{gk,ac,pk}) at +6 dB boost | Positive-peak (V_{gk}) |
|---:|---:|---:|---:|---:|
| 50 kΩ | 0.96839 | 0.03161 | 0.610 V | −0.155 V |
| 100 kΩ | 0.97321 | 0.02679 | 0.517 V | −0.248 V |
| 1 MΩ | 0.97758 | 0.02242 | 0.432 V | −0.333 V |

The 50 kΩ stress case leaves only about 155 mV between the positive (V_{gk}) peak and zero-grid bias at the 2.1 V input / maximum-boost screening condition. This is the most important present line-stage headroom risk. It is not proof of clipping, because actual nonlinear cathode tracking, grid current and waveform compression require a nonlinear transient model; it is a clear reason not to accept the small-signal headroom estimate as sufficient.

At tone-flat, the 50 kΩ follower residual (V_{gk}) peak is approximately 0.306 V, leaving approximately 0.459 V negative bias at the positive peak. Maximum tone boost consumes most of this margin. If the true minimum output-stage input impedance is 100 kΩ rather than 50 kΩ, the estimated margin improves to about 248 mV. The 50 kΩ case remains the controlled netlist stress condition.

**Required next action:** run nonlinear transient analysis of the complete ECC83S gain/follower pair at 2.1 V RMS input, volume maximum, tone-flat and maximum bass/treble boost; include 50 kΩ, 100 kΩ and 1 MΩ loads, grid current, coupling-capacitor charging, and at least low/nominal/high tube-model variants. The current Koren subcircuit may not model grid current accurately; verify the model's grid-current behavior before treating the result as predictive.

### 2.4 Output coupling capacitor in the line-stage candidate

The 22 µF follower output capacitor with a 50 kΩ load has a simple RC corner (using 50 kΩ alone) of:

[
f_c=\frac{1}{2\pi\times50,000\times22\,\mu F}=0.145\,Hz
]

At 10 Hz the ideal single-pole amplitude loss is approximately 0.0009 dB. This excludes tube output resistance, relay/input impedance, capacitor tolerance/ESR and any following coupling network. The capacitor's voltage rating must be based on actual DC and credible fault voltage, not this AC corner calculation.

## 3. ECC83S input capacitance loading at 50 kHz

Using the existing estimate (R_g=1\,M\Omega) in parallel with (C_{in}=35.9\,pF):

[
Z_{in}(f)=\left(\frac{1}{R_g}+j2\pi f C_{in}\right)^{-1}
]

| Frequency | \\(|Z_{in}|\\) | Phase |
|---:|---:|---:|
| 1 kHz | 975.5 kΩ | −12.7° |
| 10 kHz | 405.3 kΩ | −66.1° |
| 20 kHz | 216.4 kΩ | −77.5° |
| 50 kHz | 88.32 kΩ | −84.9° |
| 200 kHz | 22.16 kΩ | −88.7° |

This confirms that the tone network sees a strongly capacitive load at the upper end of PERF-001. The 35.9 pF estimate is model-dependent; wiring, socket, grid-stopper and relay capacitance are not included.

For perspective, if the tone network's Thevenin output were a simple 150 Ω source, its loading loss into 88.32 kΩ would be negligible (about 0.015 dB at 50 kHz). However, the network's actual output impedance is not 150 Ω merely because its **input** is driven from an 89.7 Ω E88CC buffer. The network's output Thevenin impedance depends on its resistor/potentiometer topology and control setting. The exact R/C/pot values and schematic are not present in the controlled G3 note. Therefore a complete 10 Hz–50 kHz tone-network transfer calculation cannot yet be performed without inventing the circuit.

The ESP Figure 3 reference reports about 0.3 dB flat-position deviation with 100 kΩ load and 0.03 dB with 1 MΩ load. The project load magnitude is about 88 kΩ at 50 kHz, so the 100 kΩ published result is a warning, not a transferable project prediction. The exact project network must be reconstructed/synthesized and analyzed as a two-port with the complex 1 MΩ || 35.9 pF load.

## 4. LL1970 transformer output calculations

### 4.1 Differential voltage and primary drive

For the LL1970 balanced 1+1 secondary connection, use the stated 5.5:1 half-winding ratio for first-order calculations:

| XLR differential output | Ideal primary differential drive |
|---:|---:|
| 1.00 V RMS | 5.50 V RMS |
| 5.00 V RMS | 27.50 V RMS |

At the PERF-003 20 Hz THD test point of 1 V RMS differential, the ideal primary voltage is 5.5 V RMS. This is well below the cited 90 V RMS saturation statement, but that manufacturer statement is frequency-dependent and the published source discrepancy remains unresolved.

### 4.2 Low-frequency flux screen

The LL1970 datasheet gives 90 V RMS maximum primary input before saturation at 50 Hz (equivalent to 16 V RMS output); Lundahl's product page labels the same 90 V figure at 30 Hz. These statements conflict. For a fixed core and sinusoidal voltage, the first-order flux condition scales approximately with (V/f).

Using the more conservative datasheet label only as a screening assumption:
- 90 V RMS at 50 Hz scales to 36 V RMS at 20 Hz.
- With 5.5:1 ratio, this corresponds to approximately 6.55 V RMS differential output at 20 Hz.
- A 5 V RMS differential output at 20 Hz would therefore have only about 1.31:1 voltage margin (2.34 dB) under this extrapolation.
- The approved 20 Hz THD test is at 1 V RMS, corresponding to 5.5 V RMS primary, about 6.55:1 below the extrapolated 36 V primary level.

This is not a guaranteed LL1970 20 Hz rating. It is a conservative V/f screen pending written Lundahl clarification. The 5 V maximum-output acceptance requirement is at 1 kHz, not 20 Hz. Do not claim 5 V at 20 Hz is supported by this estimate.

### 4.3 Open-loop output impedance and feedback requirement

Using the existing E88CC typical-point approximation (r_p=2.6\,k\Omega), LL1970 primary half DCR 660 Ω, secondary half DCR 18 Ω, and half-winding ratio 5.5:

[
Z_{leg,ol}\approx\frac{2,600+660}{5.5^2}+18=125.8\,\Omega
]

[
Z_{diff,ol}\approx2Z_{leg,ol}=251.6\,\Omega
]

If PERF-007 is ultimately defined as 150 Ω differential, the idealized feedback reduction (Z_{cl}=Z_{ol}/(1+T)) requires:

[
T\geq\frac{251.6}{150}-1=0.677
]

This is a minimum loop-gain magnitude at each frequency under the simplified scalar model. It does not specify feedback winding polarity, feedback resistor, phase margin or stability. Lundahl's tertiary winding makes feedback possible but does not establish a stable loop. The approved output-impedance requirement remains definitionally open; this note does not change it.

## 5. RCA ECC99 output follower calculations

Using the G4 candidate typical point:
- (I_a=18\,mA), (V_{ak}\approx150\,V), (P_a=2.70\,W).
- JJ ECC99 maximum anode dissipation is 3.5 W, leaving 0.80 W (22.9%) nominal headroom to the stated maximum.
- With (R_k=5.6\,k\Omega), (P_{Rk}=I^2R=1.814\,W). A nominal 5 W resistor is only a starting class; actual derating depends on ambient temperature, mounting and ventilation. A 3 W part would have inadequate thermal margin under a conservative 50% derating convention.
- Using (g_m=9.5\,mS), (r_p=2.3\,k\Omega), μ≈22, and a 10 kΩ load: (R_k\parallel R_L=3.59\,k\Omega).
- First-order cathode-follower gain:
[
A_v\approx\frac{22\times3.59k}{2.3k+23\times3.59k}=0.931
]
or approximately −0.62 dB.
- First-order output impedance is approximately 98 Ω before coupling capacitor and wiring.
- A 100 µF coupling capacitor has (X_C=79.6\,\Omega) at 20 Hz; combining this reactance with 98 Ω gives approximately 126 Ω magnitude in the simplified series model.

This supports the existing RCA candidate as plausible against the 150 Ω target at 20 Hz, but it does not prove it: exact bias, tube spread, output relay/contact resistance, cable capacitance, capacitor ESR/ESL and load must be modeled. The 100 µF capacitor's DC rating and short-circuit fault protection remain open. The RCA output must include independent DC-fault monitoring/muting; a coupling capacitor alone is not fail-safe.

## 6. E88CC LL1970 driver operating-point screen

The G4 upper-current screen uses 13 mA per triode, approximately 100 V anode-to-cathode:
- (P_a=100\times0.013=1.30\,W) per triode.
- Against the JJ E88CC 1.5 W maximum, nominal dissipation headroom is 0.20 W (13.3%).
- With 270 V center-tap rail and 660 Ω primary half DCR, the winding drop at 13 mA is 8.58 V; the approximate anode node is 261.4 V.
- Holding (V_{ak}=100\,V) implies cathode near 161.4 V.
- A 110 V heater reference gives heater-to-cathode difference approximately −51.4 V, within the cited −60 V polarity limit by only 8.6 V.

This point is not robustly closed: heater-reference tolerance/transients could consume the 8.6 V H-K margin; the exact E88CC H-K polarity and JJ production datasheet revision must be confirmed. Grid bias, cathode-tail current sharing, drive swing, transformer DC balance and per-triode current matching are not solved. Use this only as a warning-level upper-current feasibility point, not a selected bias.

## 7. E88CC volume-buffer and ECC83S dissipation/resistor checks

- E88CC volume-buffer candidate: 1.181 W plate dissipation against 1.5 W maximum leaves 0.319 W (21.3%) nominal margin. Cathode resistor dissipation is 0.980 W; a 3 W class is preliminary only and requires actual temperature derating. The Koren E88CC model mismatch against the JJ typical point is material, so the calculated point needs independent curve validation.
- ECC83S line gain triode: 0.173 W plate dissipation; cathode follower: 0.340 W. These are below the ECC83S 1 W per-section maximum, subject to datasheet revision and actual operating conditions. The 40.2 kΩ follower cathode resistor dissipates 0.162 W at the stated point; 1 W is a preliminary class, not a finalized part.
- ECC99 RCA follower: see Section 5.
- Unused triode sections and all phono/indicator sections must be included in the final tube-section schedule; this note does not certify the full complement.

## 8. B+ and heater arithmetic reconciliation

The current conditional rail schedule is:

| Candidate rail | Current | DC tube-load power |
|---|---:|---:|
| 250 V | 59.772–59.872 mA | 14.943–14.968 W |
| 180 V | 48.028 mA | 8.645 W |
| 270 V CT | 20–52 mA | 5.40–14.04 W |
| **Total** | **127.8–159.9 mA across different rails** | **28.99–37.65 W** |

The rail powers sum as (ΣV_iI_i). This is tube-load DC power only. It excludes dropping resistors, filters, regulators, rectifier losses, transformer losses, startup and any optional 0D3/VR150 branch. Do not multiply the mixed-rail current by one rail voltage.

Nominal heater load:
- Audio and two 6E5 indicators: 5.20 A at 6.3 V = 32.76 VA.
- Separate EZ81 heater: 6.3 V / 1.0 A = 6.30 VA; combined nominal total 39.06 VA.
- Separate GZ34S heater alternative: 5.0 V / 1.9 A = 9.50 VA; combined nominal total 42.26 VA.

These are sums of nominal heater VA, not transformer winding ratings. No allowance is yet included for winding regulation, RMS waveform (especially DC heater rectification), temperature rise, cold-start, or margin.

**B+ transformer/rectifier sizing cannot yet be completed.** The 250 V, 180 V and 270 V CT labels are not a defined rectifier/filter topology. The repository has not selected whether these rails come from separate secondaries, a common rectified bus plus dropping/regulated branches, or another arrangement. Without that decision and actual load currents per winding, a secondary RMS voltage, winding RMS current, VA, reservoir capacitor and effective series resistance would be invented. GZ34S remains the leading current-capacity candidate, not selected. Its JJ datasheet capacitor-input examples are tied to specific secondary voltage, reservoir capacitance and effective series resistance; headline current alone is insufficient.

## 9. Tone-network calculation blocker and immediate synthesis requirement

The controlled G3 note identifies the ESP restricted-range passive Figure 3 topology, proposed 100 Hz bass and 10 kHz treble transition regions, approximately 6 dB flat loss and <6 dB maximum boost. It explicitly does not contain the Figure 3 component values or a project schematic. The 35.9 pF ECC83S input load is known only as a first-order model estimate.

The next circuit-level tone task must therefore create a project-owned schematic and exact R/C/potentiometer values, then solve its complex two-port transfer. The source material confirms the topology's qualitative characteristics and loading sensitivity, but the ESP page states its circuits were simulated and not built/tested. It is not acceptable to copy its nominal 0.03 dB / 1 MΩ result as a project result or to invent missing component values.

For this candidate, include:
- E88CC buffer output impedance (approximately 89.7 Ω nominal model estimate);
- both stereo-ganged linear potentiometer tracks and their wiper/source impedances;
- all bass/treble R/C components;
- the 1 MΩ || 35.9 pF ECC83S input load;
- relay/contact and wiring capacitance;
- DIRECT matched reference-pad port impedances;
- 10 Hz–200 kHz AC sweep, with 10 Hz, 20 Hz, 20 kHz and 50 kHz reported explicitly;
- all-flat, independent bass/treble extremes and combined extremes.

## 10. Safety, limitations and verification plan

- All B+ and mains work is potentially lethal. No construction, live probing or servicing is authorized by these calculations. Require a competent person, rated equipment, safe discharge procedure and voltage verification.
- Bleeders do not prove capacitors are discharged. Protective earth must remain bonded.
- Do not use generic creepage/clearance values; apply the relevant product standard to actual design conditions with qualified review.
- Review single faults for rectifier, filter capacitors, bleeders, heater references, H-K insulation, output coupling capacitors, feedback components, transformers and mute relays.
- No complete heater H-K transient analysis, transformer insulation review, thermal test, SPICE simulation, physical measurement or qualified safety review has been performed.

### Required simulation/measurement sequence

1. Reconstruct the exact passive tone network and matched DIRECT pad; run linear AC and tolerance analysis with the complex ECC83S input load.
2. Run nonlinear transient and distortion analysis for the ECC83S gain/follower pair at the signal levels in Section 2; verify Koren grid-current behavior.
3. Build the full LL1970 push-pull model from manufacturer winding data or a documented measured/model parameter set; derive feedback polarity and loop transfer, then assess gain/phase margin.
4. Build a complete active differential tube candidate with actual operating points and compare equal-condition gain, output impedance, CMRR, THD, noise, load/cable behavior and B+ burden.
5. Freeze a rail topology before transformer secondary/VA calculations; calculate rectifier PIV, peak current, first-capacitance, ESR, ripple, startup, no-load/high-mains and loaded/low-mains conditions.
6. Complete per-tube H-K, plate dissipation, resistor thermal and single-fault checks for all sections.
7. Preserve schematic, netlist, exact model source, simulator version, directives, logs, raw data, plots and scripts. No simulation is complete until artifacts and results are inspected.

## 11. Sources

**Project-controlled primary sources:**
- JJ Electronic ECC83S datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc83s.pdf
- JJ Electronic E88CC datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf
- JJ Electronic ECC99 datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc99.pdf
- JJ Electronic GZ34S datasheet: https://www.jj-electronic.com/images/stories/product/rectifying_tubes/pdf/gz34s.pdf
- Lundahl LL1970 datasheet: https://www.lundahltransformers.com/wp-content/uploads/datasheets/1970.pdf
- Lundahl line-output application information: https://www.lundahltransformers.com/line-output/
- Elliott Sound Products, “Equalisers”, Figure 3 and load-sensitivity discussion: https://sound-au.com/articles/eq.htm

**Model provenance:** curated JJ Koren model subset in `simulation/models/`, copied from the source library identified in `simulation/models/README.md`. The E88CC model has a documented typical-point mismatch.

**No simulation, physical measurement or safety review is claimed.** All tube and transformer choices and operating points remain proposals pending review and explicit approval.
