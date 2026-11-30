# RCA ECC99 Cathode-Follower Output Stage — Nonlinear and Impedance Screen

**Revision:** 0.1  
**Created:** 2026-11-30T10:56:22+02:00 (Europe/Vilnius)  
**Status:** Engineering-selected candidate; verification open  
**Gate:** G4 output stage / G1 integrated architecture  
**Requirements:** OUT-001, OUT-003, OUT-004, OUT-006, OUT-007, OUT-008, PERF-001 through PERF-005, PERF-007, PERF-011  
**Calculation script:** `analysis/rca/ecc99_cathode_follower_screen.py`  
**Evidence class:** Quasi-static nonlinear Koren-model calculation plus small-signal analytical estimates. Not SPICE, measurement or a verified design.

## 1. Selected candidate for continued development

Carry one JJ ECC99 per channel, using one triode section as a single-ended cathode follower:

- B+ = 250 V.
- Cathode resistor = 5.6 kΩ to the defined signal return.
- Grid DC reference = +96 V.
- Nominal cathode voltage ≈100 V.
- Nominal anode current ≈17.85 mA.
- Output coupling capacitor = 220 µF, positive terminal toward the cathode.
- Acceptance load = 10 kΩ.
- The second triode section's safe termination and the heater-reference implementation must be defined in the complete schematic; neither is silently assumed complete here.

This choice retains the JJ ECC99 datasheet's typical operating region (approximately 150 V anode-to-cathode, −4 V grid-to-cathode, 18 mA), limits tube dissipation, and avoids the doubled B+ current of paralleling both triodes. The nominal B+ current is 17.85 mA per channel, 35.69 mA stereo. Heater load is 0.80 A per tube at 6.3 V, or 1.60 A / 10.08 VA stereo.

## 2. Sources and model provenance

- JJ Electronic, **ECC99** datasheet, current manufacturer PDF: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc99.pdf
- JJ ECC99 typical values: (U_a=150,V), (U_g=-4,V), (I_a=18,mA), (g_m=9.5,mA/V), (r_p=2.3,k\Omega), (mu=22). Limiting values include (W_a=3.5,W), (I_k=60,mA), (U_{k/f}=200,V), (U_a=400,V), heater 6.3 V / 0.8 A.
- Curated third-party Koren model: `simulation/models/JJ_Triodes_Koren.lib`, parameters (mu=23.21), (EX=1.482), (KG1=460.3), (KP=178.32), (KVB=300), (VCT=0). The repository model-validation note reports close typical-point agreement for ECC99; the model is not manufacturer-supplied or JJ-endorsed.

The model-derived Q-point values are close to the datasheet typical point: (g_m=9.66,mA/V) versus 9.5 mA/V, (r_p=2.345,k\Omega) versus 2.3 kΩ, and (mu_{local}=g_mr_p\approx22.65) versus 22. These comparisons validate only a typical point, not the complete signal trajectory or production spread.

## 3. Quiescent-point calculation

The Koren equation was solved at (V_{B+}=250,V), (R_k=5.6,k\Omega), and grid reference (V_g=96,V):

| Quantity | Calculated value |
|---|---:|
| Cathode voltage | 99.937 V |
| Cathode/anode current | 17.846 mA |
| Anode-to-cathode voltage | 150.063 V |
| Grid-to-cathode voltage | −3.937 V |
| Plate dissipation | 2.678 W |
| Cathode-resistor dissipation | 1.783 W |
| Model (g_m) | 9.663 mA/V |
| Model (r_p) | 2.345 kΩ |

Plate dissipation is 0.822 W below the JJ 3.5 W limiting value (23.5% of the limit). The 5.6 kΩ cathode resistor dissipates 1.78 W nominally; a 5 W or higher component is only a preliminary rating class and requires ambient-temperature derating and startup/fault review.

## 4. 1 kHz nonlinear output screen

The script solves the cathode-node KCL over 8192 equally spaced phases. The output is loaded by 10 kΩ through an idealized coupling capacitor (its 1 kHz reactance is only 0.723 Ω). H2–H10 are extracted by Fourier projection.

| Output | Required grid drive | H2–H10 THD | H2 | (V_{gk}) range | (I_a) range | Plate dissipation range |
|---:|---:|---:|---:|---:|---:|---:|
| 1.000 V RMS | 1.073 V RMS | 0.00858% | 0.0858 mV RMS | −4.040 to −3.834 V | 17.45–18.24 mA | 2.644–2.711 W |
| 5.000 V RMS | 5.365 V RMS | 0.04315% | 2.156 mV RMS | −4.459 to −3.426 V | 15.88–19.82 mA | 2.495–2.834 W |

The model predicts no positive-grid excursion. At 1 V the calculated THD is below PERF-002's 0.01% limit, but the margin is narrow: 0.00142 percentage points, or 14.2% of the limit. At 5 V the calculated THD is below PERF-005's 0.1% limit with 0.05685 percentage points of margin. These are output-stage-only model results; upstream distortion, tube spread, model error and frequency-dependent effects are not included. The 1 V result must therefore be treated as a risk, not as proof of system compliance.

## 5. Output impedance and low-frequency coupling

Small-signal output resistance looking into the cathode, before the coupling capacitor, is estimated from the local model derivatives:

\[
Z_{stage}\approx\frac{1}{g_m+1/r_p+1/R_k}=97.39\,\Omega
\]

For (C_{out}=220\,\mu F):

- (X_C(20\,Hz)=36.17\,\Omega).
- First-order magnitude (|Z_{out}(20\,Hz)|\approx\sqrt{97.39^2+36.17^2}=103.89\,\Omega).
- Coupling high-pass corner into 10 kΩ is approximately 0.0716 Hz.
- Calculated coupling-only response loss is approximately −0.00022 dB at 10 Hz and −0.000056 dB at 20 Hz.
- At 20 kHz the capacitor reactance is approximately 0.036 Ω.

The first-order impedance estimate is below PERF-007's 150 Ω target with approximately 46 Ω margin at 20 Hz. It excludes relay/contact resistance, tube parameter variation, wiring and load capacitance, and the frequency dependence of tube parameters. It is not a measured result.

## 6. Gain and source-drive consequence

At the 10 kΩ acceptance load, the nonlinear solution requires approximately 1.073 V RMS grid drive for 1 V RMS output and 5.365 V RMS for 5 V RMS output. The corresponding large-signal voltage transfer is approximately −0.60 dB. The common line/tone/recovery architecture must provide this drive while maintaining the approved 6–12 dB connector-to-connector line gain and all THD limits.

This stage cannot repair distortion generated upstream of its input. The integrated design must allocate a total THD budget, with margin, to the line-gain/recovery stage and output buffer. The rejected ECC83S line-stage candidate is not assumed to be upstream of this stage.

## 7. Heater reference and DC-fault considerations

The candidate cathode DC level is approximately +100 V. A +96 V heater midpoint reference is a preliminary nominal candidate because it places the heater close to the cathode during normal operation and keeps the startup heater-to-cathode differential nominally near +96 V if the cathode is initially at 0 V. This is not a completed heater circuit or fault analysis. The JJ ±200 V heater-to-cathode limit, actual heater waveform peaks, startup sequencing, reference-source failure, leakage, insulation and single-fault cases must be checked for both channels and both triode sections.

The 220 µF output capacitor normally blocks the +100 V cathode DC but is not sufficient by itself as connector fault protection. Retain a normally-open fail-safe output mute after the capacitor, with independent DC monitoring and defined trip behavior. Analyze capacitor short/leakage, monitor failure, relay welding, power loss and any single fault that could expose sustained DC at the RCA connector. Protective earth remains bonded.

## 8. Required verification and limitations

1. Build the complete ECC99 stage schematic, including the unused triode section disposition, grid stopper, grid return, heater reference and output mute.
2. Validate the ECC99 Koren model against the JJ plate/transfer curves over the actual signal trajectory; the current model agreement at one typical point is not full validation.
3. Run LTspice AC, transient/FFT and noise analyses with the model's capacitances, the 220 µF capacitor model, 10 kΩ load, cable capacitance, relay/contact resistance and realistic source impedance.
4. Sweep tube and resistor tolerances, including section mismatch and heater-reference variation.
5. Check 20 Hz–20 kHz output impedance and 10 Hz–50 kHz response under the full interface load envelope.
6. Measure 1 kHz THD at 1 V and 5 V, and 20 Hz / 20 kHz THD with the approved 10 Hz–200 kHz harmonic-integration bandwidth.
7. Perform qualified DC-fault, stored-energy, heater-cathode, thermal and single-fault reviews before hardware release.

The equations were evaluated with Python/NumPy/SciPy; the committed script is a reproduction artifact and has not been separately executed from a clean checkout. No LTspice/SPICE run, physical measurement, safety review or hardware work is claimed.

## 9. Decision and status

D-024 carries this ECC99 cathode-follower as the preferred RCA output-stage candidate for further integration. It does not approve the complete schematic or close G4. The design is analytically promising for output impedance and maximum-level THD; the narrow modelled THD margin at 1 V is an explicit unresolved risk. G1/G4 remain OPEN.
