# G2 — LL1941 Loaded MC SUT Gain, Loading and Noise Screen

**Revision:** 0.3  
**Updated:** 2026-11-30T22:29:22+02:00 (Europe/Vilnius)  
**Status:** Analytical engineering screen; proposal only, no transformer or MC load approved  
**Gate:** G2 PHONO MM/MC  
**Recorded:** 2026-11-30T21:09:00+02:00 (Europe/Vilnius)  
**Calculation script:** `analysis/phono/ll1941_loaded_screen.py`

## 1. Objective and affected requirements

Refine the existing ideal-ratio LL1941 MC step-up transformer (SUT) comparison by including the published primary and secondary winding DC resistances, the provisional 47 kΩ secondary load, representative cartridge source resistances, and the existing 41.412 dB MM/RIAA gain candidate.

Affected requirements: PH-001 through PH-005, IN-003, SYS-002, PERF-006, PERF-011/012 and DATA-001.

This note does not approve the 47 kΩ secondary load, MC cartridge envelope, LL1941 selection, ratio-switching arrangement, gain, or phono overload limits.

## 2. Source data and assumptions

### Manufacturer data

Lundahl catalogue 2020.05, LL1941 entry:
- Two primary windings, each 0.8 Ω DC resistance.
- Two secondary windings, each 105 Ω DC resistance.
- Series/series connection: 1:16.
- Parallel/series connection: 1:32.
- Published response: 10 Hz–100 kHz ±1.0 dB with 10 Ω source and open-circuit secondaries (no load).
- Amorphous cobalt core, dual-coil structure, mu-metal housing.

The published response condition is not the loaded cartridge condition evaluated here. The catalogue does not provide the complete equivalent-circuit parameters required for a reliable loaded frequency-response simulation in this calculation.

### Cartridge reference cases

- Denon DL-103: 0.3 mV at 1 kHz, 50 mm/s; 40 Ω electrical impedance at 1 kHz; recommended load at least 100 Ω when not using a transformer.
- Ortofon MC Quintet Red: 0.5 mV at 1 kHz, 5 cm/s; 7 Ω DC internal impedance; recommended load greater than 20 Ω.

The cartridge impedances are treated as purely resistive at 1 kHz for this screen. This is an approximation, not a broadband cartridge model.

### Explicit assumptions

- Secondary load: 47.0 kΩ, provisional.
- Temperature: 293.15 K.
- MM/RIAA gain after the SUT: 41.412 dB at 1 kHz, from the existing analytical MM candidate.
- Following line gain: +10.0 dB, provisional G1 gain-budget case only.
- Transformer ideal turns ratio plus published winding DCR; no leakage inductance, magnetizing inductance, interwinding capacitance, core loss, frequency-dependent winding loss or magnetic pickup.
- Noise comparison uses a flat 20 kHz rectangular bandwidth and all resistances at the same temperature. It excludes tube noise, hum, RIAA weighting and cartridge impedance variation with frequency.

## 3. Calculation method

For turns ratio (n=N_s/N_p), primary winding resistance (R_p), secondary winding resistance (R_s), cartridge source resistance (R_c), and secondary load (R_L):

[
R_{cart}=R_p+rac{R_L+R_s}{n^2}
]

The secondary Thevenin resistance is:

[
R_{th,s}=n^2(R_c+R_p)+R_s
]

The loaded secondary voltage gain relative to the cartridge open-circuit voltage is:

[
A_v=nrac{R_L}{R_L+R_{th,s}}
]

The secondary output-noise resistance, with all resistors at the same temperature, is:

[
R_{noise}=R_{th,s}parallel R_L
]

[
e_n=sqrt{4kTR_{noise}}, qquad
V_{n,20k}=e_nsqrt{20,000}
]

The phono and system outputs are then calculated from the loaded secondary voltage using the stated 41.412 dB and +10.0 dB gains.

## 4. Loaded results

The series-connected secondary resistance is 210 Ω in both configurations. Primary DCR is 1.6 Ω at 1:16 and 0.4 Ω at 1:32.

| Cartridge / ratio | Cartridge load | Loaded voltage gain | Secondary signal | Phono output | System output |
|---|---:|---:|---:|---:|---:|
| DL-103, 1:16 | 186.0 Ω | 13.00 V/V (22.28 dB) | 3.899 mV | 0.459 V RMS | 1.451 V RMS |
| DL-103, 1:32 | 46.5 Ω | 16.98 V/V (24.60 dB) | 5.094 mV | 0.599 V RMS | 1.895 V RMS |
| Quintet Red, 1:16 | 186.0 Ω | 15.22 V/V (23.65 dB) | 7.610 mV | 0.895 V RMS | 2.831 V RMS |
| Quintet Red, 1:32 | 46.5 Ω | 27.45 V/V (28.77 dB) | 13.726 mV | 1.615 V RMS | 5.107 V RMS |

The 1:32 DL-103 case with the fixed 47 kΩ secondary load presents only 46.5 Ω and fails its stated minimum 100 Ω loading recommendation. This rejection applies to the fixed-47-kΩ case only; Sections 13–15 calculate selectable 102 kΩ and 511 kΩ secondary loads that present approximately 100 Ω and 500 Ω respectively. The 1:16 setting meets both cited cartridge loading recommendations with the 47 kΩ baseline.

The 1:32 Quintet Red case gives approximately 8.0 dB more signal at the MM input than the 5.5 mV 2M Red reference used in the MM gain design. Its internal-stage overload margin is not established; the fact that volume attenuation occurs downstream does not protect the phono stages ahead of the volume control.

The loaded model reduces gain materially compared with the ideal-ratio estimates in the previous MC comparison. In particular, DL-103 at 1:16 produces approximately 1.44 V RMS after the provisional line gain, not the previous idealized 1.77 V RMS. This is not a requirement failure: 2 V RMS is the S/N reference, not a minimum output requirement.

## 5. Source-plus-transformer thermal-noise screen

| Cartridge / ratio | Secondary noise density | Flat 20 kHz noise | Signal/noise |
|---|---:|---:|---:|
| DL-103, 1:16 | 11.95 nV/√Hz | 1.690 µV RMS | 67.26 dB |
| DL-103, 1:32 | 18.90 nV/√Hz | 2.673 µV RMS | 65.60 dB |
| Quintet Red, 1:16 | 6.10 nV/√Hz | 0.862 µV RMS | 78.92 dB |
| Quintet Red, 1:32 | 10.40 nV/√Hz | 1.471 µV RMS | 79.40 dB |

These figures include cartridge source resistance, LL1941 winding DCR and the 47 kΩ secondary load in the simplified equivalent resistance. They exclude the MM tube stage's input-referred noise, hum, resistor noise elsewhere in the RIAA chain and frequency-dependent RIAA weighting. They are not predicted system S/N results and cannot be compared directly with PERF-006's A-weighted system measurement.

## 6. Comparison with direct active MC gain

Using the provisional 2.00 V RMS system reference and +10 dB line gain, the phono output target is:

[
V_{phono}=rac{2.00}{10^{10/20}}=0.6325 V_{RMS}
]

The required net phono gains are:
- DL-103, 0.3 mV: 66.48 dB.
- Quintet Red, 0.5 mV: 62.04 dB.

Relative to the existing 41.412 dB MM/RIAA candidate, a direct active MC pre-gain block placed ahead of the MM/RIAA chain would need approximately:
- 25.07 dB additional gain for the DL-103 reference.
- 20.63 dB additional gain for the Quintet Red reference.

This is gain arithmetic only. It does not demonstrate that a tube-only MC input can achieve sufficiently low input-referred noise, adequate overload margin, stable operation or acceptable hum. No validated tube-noise model or measured input-noise data are available in the current evidence package. A direct active tube MC topology therefore remains an open comparison, not rejected.

## 7. MM input capacitance budget issue

The current MM netlist includes a fixed 50 pF input shunt capacitance, described as socket/wiring/connector parasitics. Two different Miller estimates must be distinguished:

- JJ E88CC manufacturer typical capacitances: Cgk = 3.1 pF and Cga = 1.4 pF. At |Av| = 19.1 V/V, Cin ≈ 3.1 + 1.4(1 + 19.1) = 31.24 pF.
- Third-party Koren model capacitances: Cgk = 3.7 pF and Cga = 2.3 pF. At the same gain, Cin ≈ 49.93 pF.

With the assumed 50 pF fixed shunt allowance, the corresponding first-order totals are approximately 81.2 pF (JJ typical data) and 99.9 pF (Koren model parameters). The earlier revision's characterization of 99.9 pF as the nominal result was incorrect: it is the Koren-parameter estimate, not the JJ typical-data estimate.

Neither result is a guaranteed production maximum. The Koren capacitance parameters are not validated, while the JJ datasheet gives typical values without tolerances. Socket, relay, grid-stopper, PCB/wiring parasitics, tube spread and measurement uncertainty still require a physical input-capacitance budget and later measurement. The 100 pF preamplifier input-capacitance proposal remains unapproved; external tonearm/interconnect capacitance must still be added when checking total cartridge loading.

## 8. Engineering disposition

1. Retain LL1941 1:16 as the conservative SUT working configuration for the two cited cartridge examples.
2. Retain 1:32 only as an optional sensitivity configuration, not the baseline. With the corrected complete-MM-interface E96 settings (116 kΩ for the nominal 100 Ω case and 1.24 MΩ for the nominal 500 Ω case, with the 47 kΩ load removed), it presents approximately 101.8 Ω and 501 Ω real part at 1 kHz to the DL-103. The high-frequency complex impedance is substantially lower in magnitude; see the 2026-12-02 reconciliation below.
3. Do not freeze LL1941, 47 kΩ secondary loading or relay ratio switching.
4. Keep direct active tube MC gain as a live alternative until a defensible input-noise and overload comparison is available.
5. Prioritize a complete MM input-capacitance budget and nonlinear overload analysis before declaring either MC route adequate.

This is an engineering recommendation under the user's delegated engineering workflow, not an approved component decision or G2 gate approval.

## 9. Limitations and next calculations

- Obtain the complete LL1941 equivalent-circuit data or manufacturer confirmation of loaded response with representative cartridge source impedances and the actual MM input load.
- Model cartridge impedance versus frequency, transformer magnetizing/leakage inductance, winding capacitance and core behavior; assess low-frequency flux and high-frequency resonance.
- Calculate overload from groove-velocity cases through each phono stage, including the 1:32 Quintet Red case.
- Develop an input-referred noise model for the E88CC MM input and compare it with the direct active MC stage; do not infer tube noise from the Koren DC model.
- Resolve MM connector capacitance with an explicit parasitic budget and component/layout envelope.
- Compare a switched loading network against a fixed SUT ratio; evaluate contact resistance, parasitic capacitance, grounding and switching transients.
- Complete PHONO B+ ripple/noise coupling comparison in G2/G5.

No LTspice/SPICE simulation, physical transformer measurement, hardware noise measurement, qualified safety review or gate approval was performed.

## 10. Sources

1. Lundahl Transformers, *Catalogue 2020.05*, LL1941 entry: https://www.lundahltransformers.com/wp-content/uploads/catalogue/Catalogue_20200514.pdf
2. Denon, *DL-103 Owner's Manual*, specification table: https://www.denon.com/on/demandware.static/-/Library-Sites-denon_apac_shared/default/dw78e89003/downloads/dl-103-owners-manual-global.pdf
3. Ortofon, *MC Quintet Red* official product specifications: https://ortofon.us/products/mc-quintet-red
4. Existing project MM/RIAA candidate: `docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md`, `simulation/phono/mm_phono_candidate.cir`.
5. JJ E88CC manufacturer typical capacitances: `docs/datasheets/JJ_E88CC_6922_DATASHEET_TRANSCRIPTION.md`.

**Evidence classification:** LL1941 and cartridge data are manufacturer specifications. Loaded gain, reflected loading and thermal-noise values are first-order analytical calculations. Cartridge source-resistance simplification and flat bandwidth are assumptions. Topology recommendation is engineering judgment. No simulation or measurement is claimed.


## 11. MM/RIAA gain reference-plane correction — 2026-11-30

The shared MM/RIAA gain used in this loaded SUT calculation is corrected from 41.34 dB to 41.412 dB. The prior integrated calculation counted the E88CC follower's approximately 90 Ω output resistance both in its gain into the RIAA load and again in the RIAA transfer. The corrected gain uses the loaded follower transfer followed by the RIAA network's loaded-node-to-grid transfer (−20.080 dB).

Updated SUT-fed levels:
- DL-103 1:16: 0.459 V RMS phono, 1.451 V RMS system.
- DL-103 1:32: 0.599 V RMS phono, 1.895 V RMS system.
- Quintet Red 1:16: 0.895 V RMS phono, 2.831 V RMS system.
- Quintet Red 1:32: 1.615 V RMS phono, 5.107 V RMS system.

The loaded secondary voltages and cartridge reflected loads are unchanged. This corrects gain propagation only; transformer selection, loading, topology and overload margins remain unapproved.


## 12. Manufacturer connection and grounding topology — 2026-12-01

The current one-page LL1941 manufacturer datasheet provides explicit pin-level connection drawings for both ratios. This is not captured by the resistive gain/noise equivalent circuit and must be carried into the eventual MC input schematic.

- **1:16 serial-series:** the manufacturer identifies the cartridge ground as the primary centre tap. For an unbalanced phono preamp input, connect pins 9 and 8 to input ground. If the cartridge cable is unbalanced/coaxial, the manufacturer specifically says to ground the cartridge through pin 2, not through pins 1+4.
- **1:32 parallel-series:** the manufacturer identifies cartridge ground through the primary “cold” connection. For an unbalanced phono preamp input, connect pins 9 and 8 to input ground.
- The pin-layout drawing identifies pin 8 as “Can + core”.

These are manufacturer wiring instructions for the transformer. They do **not** by themselves decide whether input signal ground, transformer can/core, chassis and protective earth are bonded at one point or multiple points in this preamplifier. The project grounding plan must define those bonds without compromising protective earth. No ground-lift or PE-disconnection workaround is permitted.

The 1:16 and 1:32 wiring options therefore require separate schematic representations and a grounding/return-path review before ratio switching is considered. The existing gain/loading/noise calculations do not model electrostatic coupling, interwinding capacitance, common-mode pickup, chassis-current paths, hum or crosstalk. The transformer can's mechanical mounting and its magnetic orientation relative to the PSU, mains transformer and motors also remain open. A ratio-switching relay arrangement must change the primary series/parallel topology and its prescribed primary ground path together; switching only one winding connection while retaining the other ratio's ground scheme is not equivalent to the manufacturer's wiring. The transition must also avoid winding shorts or momentary floating/incorrectly referenced primary states. No switching circuit is defined or approved.

**Source:** Lundahl, LL1941 one-page manufacturer datasheet, connection alternatives and notes, especially the 1:16 and 1:32 drawings; https://www.lundahltransformers.com/wp-content/uploads/datasheets/1941.pdf. The drawings were inspected directly; no physical transformer wiring or measurement was performed.


## 13. Secondary-load values for PH-003 selectable cartridge loading — 2026-12-01

**Supersession note (2026-12-01):** The resistive-only E96 arrangements and cartridge-load figures in this section are superseded for the complete MM interface by `docs/G2_LL1941_COMPLETE_MM_INTERFACE_LOAD_RECONCILIATION_REV0_1.md`. The integrated interface includes 1 MΩ grid return, 2.2 µF coupling, 50 pF fixed shunt and 31.24 pF E88CC input capacitance. The original values remain here as historical resistive-only calculations, not current selectable-load settings.

For the existing LL1941 resistive model, the cartridge-referred load is

\[
R_{MC}=R_{p} + \frac{R_{sec,total}+R_s}{n^2}
\]

with \(R_p=1.6\ \Omega\), \(R_s=210\ \Omega\), and \(n=16\) or \(32\). A fixed 47 kΩ secondary load gives approximately 186.1 Ω at 1:16 and 46.5 Ω at 1:32. Both are within the proposed 40–500 Ω range, but neither gives the proposed approximately 100 Ω nominal target.

The ideal total secondary loads and practical E96 resistor arrangements are:

| Target cartridge load | LL1941 ratio | Ideal total secondary load | E96 arrangement with standard 47 kΩ MM load present | Calculated cartridge load |
|---:|---:|---:|---|---:|
| 40 Ω | 1:16 | 9.620 kΩ | 12.1 kΩ in parallel with 47 kΩ | 40.009 Ω |
| 100 Ω | 1:16 | 24.980 kΩ | 53.6 kΩ in parallel with 47 kΩ | 100.240 Ω |
| 500 Ω | 1:16 | 127.380 kΩ | Replace 47 kΩ with 127 kΩ | 498.514 Ω |
| 40 Ω | 1:32 | 40.340 kΩ | 287 kΩ in parallel with 47 kΩ | 40.045 Ω |
| 100 Ω | 1:32 | 101.780 kΩ | Replace 47 kΩ with 102 kΩ | 100.214 Ω |
| 500 Ω | 1:32 | 511.380 kΩ | Replace 47 kΩ with 511 kΩ | 499.629 Ω |

The E96 values are nominal calculations only; they do not include transformer winding-resistance tolerance, resistor tolerance/tempco, switch/contact resistance or the actual loaded transformer frequency response. The values above show that a selectable 40–500 Ω MC load cannot be implemented by retaining a fixed 47 kΩ secondary termination in every setting. The MC mode must be able to parallel or replace the MM 47 kΩ load as appropriate.



### Loaded signal and phono-output sensitivity

Using the E96 load arrangements above, the LL1941 DCR model, cartridge nominal outputs at 5 cm/s, the 50 kΩ proposed phono output load and the calculated 41.370 dB MM/RIAA gain gives:

| Cartridge / ratio | Cartridge load | Loaded SUT secondary | Phono output at 1 kHz | System output with provisional +10 dB line gain |
|---|---:|---:|---:|---:|
| DL-103 / 1:16 | 40.009 Ω | 2.255 mV RMS | 0.264 V RMS | 0.835 V RMS |
| DL-103 / 1:16 | 100.240 Ω | 3.348 mV RMS | 0.392 V RMS | 1.240 V RMS |
| DL-103 / 1:16 | 498.514 Ω | 4.422 mV RMS | 0.518 V RMS | 1.637 V RMS |
| DL-103 / 1:32 | 40.045 Ω | 4.730 mV RMS | 0.554 V RMS | 1.751 V RMS |
| DL-103 / 1:32 | 100.214 Ω | 6.820 mV RMS | 0.799 V RMS | 2.525 V RMS |
| DL-103 / 1:32 | 499.629 Ω | 8.878 mV RMS | 1.039 V RMS | 3.287 V RMS |
| Quintet Red / 1:16 | 40.009 Ω | 6.397 mV RMS | 0.749 V RMS | 2.369 V RMS |
| Quintet Red / 1:16 | 100.240 Ω | 7.297 mV RMS | 0.854 V RMS | 2.702 V RMS |
| Quintet Red / 1:16 | 498.514 Ω | 7.851 mV RMS | 0.919 V RMS | 2.907 V RMS |
| Quintet Red / 1:32 | 40.045 Ω | 13.414 mV RMS | 1.571 V RMS | 4.967 V RMS |
| Quintet Red / 1:32 | 100.214 Ω | 14.865 mV RMS | 1.741 V RMS | 5.504 V RMS |
| Quintet Red / 1:32 | 499.629 Ω | 15.760 mV RMS | 1.845 V RMS | 5.835 V RMS |

The 40–500 Ω cartridge-load selection changes loaded SUT output by several decibels, especially for the 40 Ω DL-103 at 1:16. These levels are nominal 5 cm/s small-signal estimates, not overload results. A 5× stress signal is five times these secondary voltages; the corresponding low-frequency overload boundary must be recalculated for each selected load. The Section 13 secondary-voltage divider uses the resistive DCR model and selected load resistor. The Section 15 integrated noise calculation additionally includes the 2.2 µF input coupling capacitor, 50 pF fixed plus 31.24 pF Miller capacitance and 1 MΩ grid return, so its Q1-grid signal and resulting phono output are slightly lower.

The 1:16/1:32 ratio control, secondary-load selection and manufacturer-prescribed primary grounding must be coordinated. The existing 47 kΩ calculations remain valid for the fixed-load comparison only. No resistor bank, relay topology or cartridge-load setting is approved.


## 14. Selected MC load versus conditional low-frequency overload — 2026-12-01

**Supersession note (2026-12-01):** The load-dependent overload crossings below use the historical resistive-only E96 load networks from Section 13. They are not valid for the corrected complete-MM-interface E96 settings. Recalculate overload after the corrected signal/noise model has been rerun with the new resistor networks.

The SUT load changes the loaded secondary voltage and therefore the frequency-dependent overload boundary. The following uses the E96 load arrangements in Section 13, the 50 kΩ proposed phono output load, the existing three-time-constant RIAA response and the same conditional 5× constant-cartridge-voltage assumption as docs/G2_MM_CONSTANT_VELOCITY_LOW_FREQUENCY_OVERLOAD_SCREEN_REV0_1.md. The ECC83S Q4 (V_{gk}=0) input boundary is 17.950 V RMS; Q3 uses its calculated small-signal cathode-bypass response.

| Cartridge / ratio | Cartridge load | Q4 (V_{gk}=0) crossing | Q3 (V_{gk}=0) crossing | First predicted stage |
|---|---:|---:|---:|---|
| DL-103 / 1:16 | 40.009 Ω | Below 20 Hz | Below 20 Hz | No crossing above 20 Hz in this model |
| DL-103 / 1:16 | 100.240 Ω | 25.41 Hz | Below 20 Hz | Q4 |
| DL-103 / 1:16 | 498.514 Ω | 55.08 Hz | Below 20 Hz | Q4 |
| DL-103 / 1:32 | 40.045 Ω | 62.05 Hz | Below 20 Hz | Q4 |
| DL-103 / 1:32 | 100.214 Ω | 105.11 Hz | Below 20 Hz | Q4 |
| DL-103 / 1:32 | 499.629 Ω | 145.92 Hz | Below 20 Hz | Q4 |
| Quintet Red / 1:16 | 40.009 Ω | 96.68 Hz | Below 20 Hz | Q4 |
| Quintet Red / 1:16 | 100.240 Ω | 114.56 Hz | Below 20 Hz | Q4 |
| Quintet Red / 1:16 | 498.514 Ω | 125.51 Hz | Below 20 Hz | Q4 |
| Quintet Red / 1:32 | 40.045 Ω | 242.36 Hz | 64.36 Hz | Q3 |
| Quintet Red / 1:32 | 100.214 Ω | 277.04 Hz | 75.52 Hz | Q3 |
| Quintet Red / 1:32 | 499.629 Ω | 299.77 Hz | 82.19 Hz | Q3 |

For the Quintet Red / 1:32 rows, the Q4 crossing frequencies are linear-chain extrapolations beyond the earlier Q3 crossing and are not physically valid downstream overload predictions. Q3 is the first predicted limiting stage for that ratio. The load-dependent result confirms the trade-off: higher cartridge loading raises the SUT secondary signal and partial S/N, but reduces conditional low-frequency headroom. Quintet Red at 1:32 is Q3-limited under this envelope; DL-103 at 1:32 is Q4-limited for the listed loads. The DL-103 at 1:16 / 40 Ω has no predicted Q3/Q4 crossing above 20 Hz in this model, but that is not proof of real-record overload margin.

For the DL-103, 1:32 with 102 kΩ or 511 kΩ secondary load meets the ≥100 Ω cartridge-loading minimum, but this is only a load-feasibility result. The 40 Ω cartridge still makes 1:16 the preferred ratio for further engineering; 1:32 remains a nonpreferred alternative until source-impedance matching, loaded transformer response, noise and overload are independently assessed.

These are not actual record overload limits. The constant-velocity assumption, LL1941 loaded frequency response, groove-displacement constraints and grid-current behavior remain unresolved. The 5× multiplier is not an approved requirement. No load or ratio setting is selected.


## 15. SUT secondary-load versus partial noise/SNR sensitivity — 2026-12-01

**Supersession note (2026-12-01):** The selectable-load noise/SNR table below uses the historical resistive-only E96 networks and is superseded for the complete MM interface. The fixed 47 kΩ integrated-noise baseline remains separately documented in `docs/G2_MC_SUT_INTEGRATED_PARTIAL_NOISE_SCREEN_REV0_1.md`; selectable-load noise values must be recalculated with the corrected E96 arrangements before use.

Using the E96 secondary-load arrangements from Section 13, the 50 kΩ proposed phono output load, the same Blencowe/tube/resistor noise groups as the MM/MC partial budget and a flat LL1941 frequency-response assumption gives:

| Cartridge / ratio | Cartridge load | SUT/input-network RSS | Partial total output noise | Phono output at 5 cm/s | Partial S/N |
|---|---:|---:|---:|---:|---:|
| DL-103 / 1:16 | 40.009 Ω | 66.121 µV | 120.047 µV | 0.263 V | 66.80 dB |
| DL-103 / 1:16 | 100.240 Ω | 80.462 µV | 128.505 µV | 0.389 V | 69.62 dB |
| DL-103 / 1:16 | 498.514 Ω | 92.348 µV | 136.262 µV | 0.513 V | 71.51 dB |
| DL-103 / 1:32 | 40.045 Ω | 131.373 µV | 165.221 µV | 0.543 V | 70.33 dB |
| DL-103 / 1:32 | 100.214 Ω | 156.891 µV | 186.156 µV | 0.776 V | 72.39 dB |
| DL-103 / 1:32 | 499.629 Ω | 178.003 µV | 204.265 µV | 1.001 V | 73.80 dB |
| Quintet Red / 1:16 | 40.009 Ω | 40.717 µV | 108.154 µV | 0.748 V | 76.79 dB |
| Quintet Red / 1:16 | 100.240 Ω | 43.482 µV | 109.225 µV | 0.853 V | 77.85 dB |
| Quintet Red / 1:16 | 498.514 Ω | 45.098 µV | 109.878 µV | 0.917 V | 78.43 dB |
| Quintet Red / 1:32 | 40.045 Ω | 74.741 µV | 125.002 µV | 1.560 V | 81.93 dB |
| Quintet Red / 1:32 | 100.214 Ω | 78.652 µV | 127.379 µV | 1.728 V | 82.65 dB |
| Quintet Red / 1:32 | 499.629 Ω | 80.966 µV | 128.821 µV | 1.831 V | 83.05 dB |

The DL-103 / 1:32 / 40.045 Ω row is a mathematical sensitivity point only; it is below the cartridge manufacturer's ≥100 Ω loading recommendation and is not an acceptable DL-103 setting. The higher cartridge load increases the loaded SUT signal and the modeled partial S/N, but it also raises the signal presented to Q3/Q4 and reduces conditional low-frequency headroom (Section 14). The 40 Ω setting gives the DL-103 the lowest modeled noise and signal, while 500 Ω gives the highest signal/SNR; cartridge manufacturer recommendations and overload must govern the choice, not S/N alone.

**Noise limitations:** 200 Hz–20 kHz unweighted; source and winding DCR treated as resistive; ideal flat transformer response; equivalent secondary-load resistor at 293.15 K; empirical Blencowe tube noise; no core loss/noise, magnetization, leakage, winding capacitance, magnetic pickup, excess resistor noise, VREF source noise, heater hum, B+ ripple, tube spread or physical measurement. The T-pad output-network noise is outside this SUT input-load calculation. These are partial analytical S/N estimates, not a compliance result.

The analysis/phono/sut_integrated_partial_noise.py now parameterizes the secondary SUT load and prints the 47 kΩ baseline plus all nine E96 load cases. The script was inspected after editing but has not been executed as a file in this runtime. The nine load-case results above were independently calculated in Python from the stated Thevenin and noise equations. No cartridge load or SUT ratio is approved.


## 16. Secondary capacitance reflected to the MC cartridge — 2026-12-01

**Capacitance-envelope clarification (2026-12-01):** The 150–300 pF values below are stress/sensitivity cases, not a measured SUT-secondary capacitance or an approved MC input-capacitance requirement. The current integrated SUT noise/load model uses 50 pF fixed shunt plus 31.24 pF E88CC input Miller capacitance (81.24 pF total before any additional wiring/fixture capacitance). The 150–300 pF cases therefore represent additional secondary-side capacitance beyond that baseline. See `docs/G2_LL1941_FREQUENCY_DEPENDENT_LOAD_SWEEP_REV0_1.md` for the resulting frequency-dependent load sensitivity.

The MM/RIAA input-capacitance sweep used elsewhere in G2 is 150–300 pF total at the SUT secondary. For an ideal transformer with turns ratio (n=N_s/N_p), this capacitance reflects to the primary as:

\[
C_{p}=n^2 C_s
\]

| Secondary capacitance | Reflected at 1:16 | Reflected at 1:32 | Primary inductance giving a simple LC resonance at 20 kHz, 1:16 | Same, 1:32 |
|---:|---:|---:|---:|---:|
| 150 pF | 38.4 nF | 153.6 nF | 1.649 mH | 0.412 mH |
| 200 pF | 51.2 nF | 204.8 nF | 1.237 mH | 0.309 mH |
| 250 pF | 64.0 nF | 256.0 nF | 0.989 mH | 0.247 mH |
| 300 pF | 76.8 nF | 307.2 nF | 0.825 mH | 0.206 mH |

For illustration only, if cartridge inductance were 25 µH, the simple (L C_p) resonance would be approximately 115–162 kHz at 1:16 and 57–81 kHz at 1:32 over the 150–300 pF range. **25 µH is an assumed example, not a verified DL-103 or Quintet Red specification.** The cited cartridge data used for this project do not establish the actual coil inductance.

This calculation is only a first-order reflected-capacitance check. It excludes LL1941 primary/secondary winding capacitance, leakage inductance, magnetizing inductance, distributed winding effects, frequency-dependent cartridge impedance, cable placement, and damping by the selected secondary load. It does not predict actual loaded response or peaking. The manufacturer’s open-circuit ±1 dB frequency-response statement with a 10 Ω source is not a loaded response guarantee for the actual cartridge, cable and selectable secondary load.

The 1:32 configuration is more sensitive to secondary capacitance because the reflected value is four times that at 1:16. A loaded frequency-response measurement (or a manufacturer-supplied equivalent circuit validated against measurements) is required before selecting the ratio, load and cable-capacitance allowance. No input-capacitance limit or ratio is approved by this calculation.


## 17. First-order magnetizing-inductance sensitivity and the LL1941 frequency-response condition — 2026-12-01

The manufacturer specifies 10 Hz–100 kHz ±1 dB only for **serial 1:16**, with a 10 Ω source and the secondaries open/no load. The datasheet does not state this response condition for the parallel-primary 1:32 connection. The open-circuit 1:16 result is not a loaded response guarantee for either cartridge.

For a deliberately simplified primary shunt-magnetizing-inductance model,

\[
\left|H(f)\right|=\frac{f}{\sqrt{f^2+f_c^2}},\qquad
f_c=\frac{R_{eq}}{2\pi L_m}
\]

and, with the secondary resistive load reflected to the primary,

\[
R_{eq}=(R_c+R_{p,DCR})\parallel
\frac{R_{sec,total}+R_{s,DCR}}{n^2}.
\]

A −1 dB response at 10 Hz corresponds to \(f_c=5.09\ \mathrm{Hz}\). If the datasheet’s 10 Ω source is external to the primary winding, the 1:16 primary DCR adds 1.6 Ω, giving the indicative lower bound \(L_m\geq0.363\ \mathrm{H}\). If the 10 Ω condition already includes winding DCR, the corresponding value is 0.313 H. Neither value is a measured LL1941 inductance.

Using 0.363 H as the simple-model lower-bound scenario, the estimated 20 Hz attenuation for the 1:16 configuration is:

| Cartridge | Secondary load | Reflected primary load | \(R_{eq}\) | Modelled 20 Hz attenuation |
|---|---:|---:|---:|---:|
| DL-103 | fixed 47 kΩ | 184.4 Ω | 33.94 Ω | −1.92 dB |
| DL-103 | 40.009 Ω cartridge load | 38.40 Ω | 19.97 Ω | −0.76 dB |
| DL-103 | 100.240 Ω cartridge load | 98.40 Ω | 29.26 Ω | −1.50 dB |
| DL-103 | 498.514 Ω cartridge load | 498.40 Ω | 38.39 Ω | −2.33 dB |
| Quintet Red | fixed 47 kΩ | 184.4 Ω | 8.22 Ω | −0.14 dB |
| Quintet Red | 40.009 Ω cartridge load | 38.40 Ω | 7.03 Ω | −0.10 dB |
| Quintet Red | 100.240 Ω cartridge load | 98.40 Ω | 7.91 Ω | −0.13 dB |
| Quintet Red | 498.514 Ω cartridge load | 498.40 Ω | 8.45 Ω | −0.15 dB |

The corresponding \(L_m\) required to keep this simple model within 1 dB at 20 Hz is 0.312 H / 0.458 H / 0.600 H for the DL-103 at 40 / 100 / 500 Ω, and 0.110 H / 0.124 H / 0.132 H for the Quintet Red at those loads. These are model-derived requirements, not measured transformer parameters.

This result indicates that the DL-103’s 40 Ω source resistance can make the loaded 1:16 low-frequency response materially more sensitive to \(L_m\) and selected load than the open-circuit 10 Ω test suggests. The Quintet Red’s lower source resistance is less demanding in this simple model. The actual \(L_m\), core loss, winding topology and loaded response remain unknown.

**Do not apply the 1:16 \(L_m\) bound to 1:32.** The primary is reconfigured from series to parallel, the effective primary turns/inductance change, and the datasheet gives no 1:32 frequency-response condition. With two identical, perfectly coupled primary halves, the ideal winding relation is \(L_{m,1:32}=L_{m,1:16}/4\). Applying that relation to the 0.363 H 1:16 lower-bound scenario would give \(L_{m,1:32}\approx0.0907\ \mathrm{H}\). In the same simple loaded model this would imply approximately −6.1 to −10.7 dB at 20 Hz for the DL-103 across the 40–500 Ω load settings, and −1.14 to −1.49 dB for the Quintet Red. **These are deliberately hypothetical lower-bound scenarios, not a 1:32 response prediction**; the actual parallel-connected magnetizing inductance could be substantially higher, and the datasheet supplies no 1:32 validation.

The flat-SUT assumption in Sections 14–15 is therefore a conditional overload/noise comparison, not a loaded-response prediction. Any actual low-frequency attenuation would reduce the signal and improve overload margin while simultaneously causing response error. A loaded sweep with the actual cartridge-source impedance, selected load and cable/input capacitance is required.


## 18. Corrected complete-interface E96 and loaded-Lm reconciliation — 2026-12-02

Sections 13–16 already identify the old resistive-only selectable-load values as historical. Section 11's 102 kΩ/511 kΩ switch examples are also superseded for the complete MM interface. The Section 17 Lm requirement table and its 1:32 sensitivity discussion use the superseded resistive-only load model. The corrected complete-MM-interface calculation is now authoritative for selectable E96 networks.

### Corrected primary-referred Lm requirements

| Cartridge | Ratio | Load target | Corrected external network | Required primary Lm for ≤1.00 dB additional loss at 20 Hz |
|---|---:|---:|---|---:|
| DL-103 | 1:16 | 40 Ω* | 12.1 kΩ ∥ 47 kΩ | 0.310750 H |
| DL-103 | 1:16 | 100 Ω | 59 kΩ ∥ 47 kΩ | 0.459896 H |
| DL-103 | 1:16 | 500 Ω | 147 kΩ; 47 kΩ removed | 0.600576 H |
| DL-103 | 1:32 | 40 Ω* | 402 kΩ ∥ 47 kΩ | 0.312730 H |
| DL-103 | 1:32 | 100 Ω | 116 kΩ; 47 kΩ removed | 0.451833 H |
| DL-103 | 1:32 | 500 Ω | 1.24 MΩ; 47 kΩ removed | 0.587276 H |
| Quintet Red | 1:16 | 40 Ω | 12.1 kΩ ∥ 47 kΩ | 0.109695 H |
| Quintet Red | 1:16 | 100 Ω | 59 kΩ ∥ 47 kΩ | 0.123876 H |
| Quintet Red | 1:16 | 500 Ω | 147 kΩ; 47 kΩ removed | 0.132218 H |
| Quintet Red | 1:32 | 40 Ω | 402 kΩ ∥ 47 kΩ | 0.097505 H |
| Quintet Red | 1:32 | 100 Ω | 116 kΩ; 47 kΩ removed | 0.107858 H |
| Quintet Red | 1:32 | 500 Ω | 1.24 MΩ; 47 kΩ removed | 0.114142 H |

*The 40 Ω DL-103 settings are characterization-only and violate its manufacturer's ≥100 Ω recommended load.

The corrected model includes the 1 MΩ grid return behind 2.2 µF coupling, 50 pF fixed shunt, 31.24 pF E88CC input-capacitance estimate, 210 Ω secondary DCR and the appropriate primary DCR. See `docs/G2_LL1941_LOADED_LM_REQUIREMENT_REV0_1.md` for the equations, 12-case results, numerical cross-check and limitations.

### Corrected interpretation of the inferred 1:16 Lm scenario

The 0.363 H value remains an inference from the manufacturer's 1:16, 10 Hz, 10 Ω-source, open-secondary ±1 dB condition; it is not measured. In the corrected complete-interface model:
- DL-103 1:16 / 100 Ω requires 0.459896 H and loses approximately 1.5095 dB at 20 Hz if Lm is 0.363 H.
- DL-103 1:16 / 500 Ω requires 0.600576 H and loses approximately 2.3272 dB at 20 Hz if Lm is 0.363 H.
- All three Quintet Red 1:16 settings require 0.109695–0.132218 H and remain below the 0.363 H inference in this first-order model.
- The DL-103 40 Ω row is not a valid operating setting and cannot support the ratio recommendation.

For 1:32, 0.09075 H remains an idealized sensitivity scenario only, not a manufacturer specification. It falls below all valid corrected 1:32 loaded requirements. At 0.09075 H, the corrected model gives approximately −1.136/−1.354/−1.491 dB at 20 Hz for Quintet Red 40/100/500 Ω, and −8.708/−10.742 dB for DL-103 100/500 Ω. Do not treat these as predictions of the physical transformer's 1:32 response.

### Corrected loading interpretation

The corrected 1:32 DL-103 networks present approximately 101.8 Ω real part at 1 kHz for the 100 Ω target and 501 Ω for the 500 Ω target; the old fixed-47-kΩ statement of 46.5 Ω does not apply to these switched settings. However, the nominal cartridge-referred magnitude at 20 kHz falls to approximately 70 Ω for 1:32/100 Ω and 94 Ω for 1:32/500 Ω because of the complete interface capacitance. The manufacturer's ≥100 Ω recommendation is an external resistive-load recommendation; the complex response must be assessed against the actual cartridge and transformer response, not treated as a broadband resistor.

### Downstream overload consequence

The corrected 1 kHz four-triode screen shows that the 1:32 Quintet Red cases at 5× stress produce 7.89–9.27 V RMS phono output and lie outside the current D-026 phase solver's solution domain at maximum volume. This is a numerical model-domain warning, not a physical transformer failure. See `docs/G2_MM_FULL_CHAIN_SELECTABLE_LOAD_1KHZ_SCREEN_REV0_1.md`, `docs/G2_G3_D026_PHONO_STRESS_FEASIBILITY_REV0_1.md` and `docs/G2_G3_G4_MC_PHONO_FULL_CASCADE_SCREEN_REV0_1.md`.

**Disposition:** retain 1:16 as the conservative LL1941 candidate because it is the only connection with a published manufacturer low-frequency response condition. The 1:32 connection remains an unsubstantiated optional sensitivity case. No ratio or load is approved; G2 remains OPEN.

## 19. Correction — actual 49.3 kΩ MM input resistor and current E96 networks (2026-12-02)

The Section 18 complete-interface E96 table still used 47 kΩ as the external resistor while also including the 1 MΩ grid-return branch. The actual MM candidate uses a 49.3 kΩ connector resistor; the coupled 1 MΩ grid return brings the effective resistive termination to approximately 47 kΩ at 1 kHz. Therefore, the Section 18 low-load resistor arrangements and related values are superseded by the current correction.

Current complete-interface networks:
- 1:16: 12.1 kΩ ∥ 49.3 kΩ / 59 kΩ ∥ 49.3 kΩ / 147 kΩ with 49.3 kΩ removed.
- 1:32: 287 kΩ ∥ 49.3 kΩ / 116 kΩ with 49.3 kΩ removed / 1.24 MΩ with 49.3 kΩ removed.

The current authoritative complete-interface results are in:
- docs/G2_LL1941_COMPLETE_MM_INTERFACE_LOAD_RECONCILIATION_REV0_1.md
- docs/G2_LL1941_COMPLETE_INTERFACE_LOAD_TOLERANCE_REV0_1.md
- docs/G2_LL1941_LOADED_LM_REQUIREMENT_REV0_1.md
- docs/G2_LL1941_FREQUENCY_DEPENDENT_LOAD_SWEEP_REV0_1.md

For DL-103 at 1:16 / 100 Ω label, the current result is 104.571 − j1.364 Ω at 1 kHz, 0.463302 H required primary-referred Lm for ≤1 dB additional loss at 20 Hz, and −1.5284 dB at the hypothetical 0.363 H scenario. This 0.363 H remains an inference, not a measured transformer value. The 1:16/500 Ω and 1:32/100 Ω and 500 Ω networks remain unchanged because the 49.3 kΩ resistor is removed in those states.

The 1:16 connection remains the more traceable working candidate because it is the only LL1941 connection with a published low-frequency response condition. No ratio/load approval, transformer measurement, SPICE simulation or G2 gate closure is claimed.
