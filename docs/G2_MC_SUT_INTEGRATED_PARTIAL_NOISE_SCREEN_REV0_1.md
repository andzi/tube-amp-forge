# G2 — LL1941 SUT-Fed MC Integrated Partial Noise Screen

**Revision:** 0.1  
**Recorded:** 2026-11-30T23:08:53+02:00 (Europe/Vilnius)  
**Status:** Analytical partial-noise comparison; proposal only  
**Gate:** G2 PHONO MM/MC — OPEN

## 1. Objective

Extend the LL1941 loaded-gain/DCR screen by propagating the cartridge, transformer-winding, 47 kΩ secondary-load and MM input-grid thermal noise through the same candidate MM/RIAA chain. Combine those terms with the existing Blencowe empirical four-triode noise estimate and N1 RIAA resistor noise at one output reference plane and one common 200 Hz–20 kHz bandwidth.

Affected requirements: IN-003, PH-001 through PH-005, SYS-002 and DATA-001. The 47 kΩ secondary load and MC loading/gain remain proposals, not approved requirements.

## 2. Source data and assumptions

### 2.1 Manufacturer data

**Lundahl LL1941** manufacturer datasheet:
- Turns ratios: 1:16 (series/series) and 1:32 (parallel/series).
- Each primary winding DCR: 0.8 Ω.
- Each secondary winding DCR: 105 Ω.
- Published frequency response: 10 Hz–100 kHz ±1.0 dB with 10 Ω source and open-circuit secondaries (unloaded).

For the two connection options this gives:
- 1:16: primary DCR = 1.6 Ω; secondary DCR = 210 Ω.
- 1:32: primary DCR = 0.4 Ω; secondary DCR = 210 Ω.

The open-secondary response specification is not a loaded response measurement for the cartridge and 47 kΩ input condition.

**Cartridge reference cases:**
- Denon DL-103: 0.3 mV at 1 kHz, 50 mm/s; 40 Ω electrical impedance at 1 kHz, ±20%; recommended load at least 100 Ω when not using a transformer.
- Ortofon MC Quintet Red: 0.5 mV at 1 kHz, 5 cm/s; 7 Ω DC internal impedance; recommended load greater than 20 Ω.

The Denon 40 Ω and Ortofon 7 Ω values are treated as resistive source proxies for this first-order calculation. They are not broadband impedance models.

### 2.2 Circuit and thermal assumptions

- Secondary load: 47.0 kΩ, provisional.
- Secondary input grid return: 1 MΩ.
- Input coupling capacitor: 2.2 µF.
- Fixed secondary-side shunt capacitance: 50 pF.
- E88CC input Miller capacitance: 31.24 pF, calculated from JJ typical Cgk/Cga at the candidate gain. JJ values are typical, without stated tolerance.
- No external cable is assumed between the internal SUT secondary and the E88CC input; the fixed 50 pF is retained as a lumped allowance. An external SUT or additional secondary cable requires a new capacitance model.
- Resistor temperature: 293.15 K.
- Bandwidth: 200 Hz–20 kHz, 100,001 logarithmically spaced points. This preserves the lower limit of the Blencowe tube-noise evidence.
- The shared MM/RIAA candidate is unchanged: E88CC input/follower, passive N1 network and ECC83S post-RIAA gain/follower.

The Blencowe tube-noise model and N1 resistor-noise model are the same as those documented in the G2 MM integrated partial-noise report. Their limitations apply unchanged.

## 3. Equivalent-circuit calculation

For turns ratio \(n=N_s/N_p\), cartridge source resistance \(R_c\), primary DCR \(R_p\), secondary DCR \(R_s\), and secondary load \(R_L\):

\[
R_{th,s}=n^2(R_c+R_p)+R_s
\]

\[
V_{oc,s}=nV_{cart}
\]

The first-order cartridge-side reflected load is:

\[
R_{cart}=R_p+\frac{R_L+R_s}{n^2}
\]

The secondary is represented by \(V_{oc,s}\) in series with \(R_{th,s}\), feeding 47 kΩ, 50 pF fixed shunt capacitance, a 2.2 µF coupling capacitor and the 1 MΩ || 31.24 pF input grid.

The source, 47 kΩ load and 1 MΩ grid-return resistor are represented by uncorrelated Norton thermal-noise sources. Their spectra are propagated through the two-node complex admittance network and the full candidate MM/RIAA transfer. The resulting output spectra are RSS-combined with the four Blencowe tube contributions and the N1 RIAA resistor contributions.

## 4. Loaded operating cases

| Cartridge / ratio | Reflected cartridge load at 1 kHz | Secondary Thevenin resistance | 1 kHz phono output |
|---|---:|---:|---:|
| DL-103, 1:16 | 177.681 − j4.016 Ω (Z magnitude = 177.726 Ω) | 10.860 kΩ | 0.4547 V RMS |
| Quintet Red, 1:16 | 177.681 − j4.016 Ω (Z magnitude = 177.726 Ω) | 2.412 kΩ | 0.8933 V RMS |
| Quintet Red, 1:32 | 44.420 − j1.004 Ω (Z magnitude = 44.432 Ω) | 7.788 kΩ | 1.6042 V RMS |

The 1:16 case satisfies both cited cartridge loading recommendations. The 1:32 case satisfies the Quintet Red's >20 Ω recommendation, but must not be used for the cited DL-103 because 46.5 Ω is below its ≥100 Ω recommendation.

The calculated 1 kHz phono outputs are slightly below the earlier DCR-only figures because this model also includes the 1 MΩ grid return, coupling capacitor and input capacitance in the secondary loading.

## 5. Integrated partial noise results

All terms below are output-referred to the phono output and integrated over 200 Hz–20 kHz.

### 5.1 Shared MM/RIAA noise terms

| Noise source | Output contribution |
|---|---:|
| Blencowe four-triode shot/flicker estimate | 76.6849 µV RMS |
| N1 RIAA resistor noise | 12.8508 µV RMS |

These terms are common to the three SUT cases. The Blencowe result remains an average historical-valve estimate, not a JJ-specific prediction.

### 5.2 SUT secondary/input network

| Case | SUT source + winding DCR | 47 kΩ load | 1 MΩ grid return | Input-network RSS |
|---|---:|---:|---:|---:|
| DL-103, 1:16 | 78.2429 µV | 37.6100 µV | 8.1548 µV | 87.1950 µV |
| Quintet Red, 1:16 | 43.4645 µV | 9.8455 µV | 2.1383 µV | 44.6169 µV |
| Quintet Red, 1:32 | 70.1279 µV | 28.5459 µV | 6.1900 µV | 75.9678 µV |

The higher 1:32 ratio reflects more cartridge and primary winding resistance to the secondary and raises both signal and source-noise voltage. The 47 kΩ load resistor noise also depends on the loaded secondary Thevenin impedance.

### 5.3 Total included-source subtotal

| Case | 1 kHz phono signal | Partial output-noise RSS | Partial signal/noise ratio |
|---|---:|---:|---:|
| DL-103, 1:16 | 0.4547 V RMS | 116.8275 µV RMS | 71.80 dB |
| Quintet Red, 1:16 | 0.8933 V RMS | 89.6458 µV RMS | 79.97 dB |
| Quintet Red, 1:32 | 1.6042 V RMS | 108.7052 µV RMS | 83.38 dB |

The signal/noise ratios are only ratios of the modeled 1 kHz reference signal to this **partial, unweighted 200 Hz–20 kHz noise subtotal**. They are not complete phono S/N predictions, do not include A-weighting and are not compared against an approved PHONO S/N requirement.

The 1:32 Quintet case improves this partial ratio relative to 1:16 because the signal rises more than the included noise. It also raises the 1 kHz phono output to about 1.60 V RMS; the resulting downstream line-stage headroom must be checked at the actual volume/tone operating condition. Volume attenuation downstream cannot protect an overloaded phono stage.

## 6. Cross-checks

1. **Input-network equilibrium check:** at 20 Hz, 200 Hz, 1 kHz, 10 kHz and 20 kHz, the sum of the three input-network resistor/source noise contributions agrees with \(4kT\Re\{Z_{th}\}\). Maximum relative error across the checked cases/frequencies is below \(7\times10^{-16}\).
2. **N1 RIAA equilibrium check:** the R1/R2/grid-return resistor-noise superposition agrees with the passive-network equilibrium result after subtracting the 90 Ω source termination's thermal noise; maximum relative error at the same five frequencies is below \(6\times10^{-16}\).
3. **Dimensional check:** all Norton noise sources are A²/Hz; complex transfer magnitudes squared convert them to output V²/Hz; integration over frequency gives V².
4. **Signal check:** the loaded secondary-to-grid network transfer is included explicitly. The calculated 1 kHz outputs differ by less than approximately 0.1 dB from the earlier DCR-only loaded screen.

These are analytical/numerical checks, not an LTspice simulation or physical measurement.

## 7. Limitations and unresolved items

The model excludes:
- LL1941 magnetizing inductance, leakage inductance, winding capacitance, core loss/nonlinearity, frequency-dependent loss and loaded frequency response.
- Cartridge impedance variation with frequency, cartridge tolerances and cable capacitance on the primary side.
- Core/magnetic pickup, chassis/transformer coupling, hum, grounding and physical layout.
- Thermal noise of remaining tube-stage cathode/plate/grid-stopper and bias/reference resistors.
- Any additional equivalent-source noise associated with the E88CC follower beyond the Blencowe intrinsic tube-noise model.
- Tube-to-tube noise variation, microphonics, heater hum, B+ ripple, rectifier coupling and downstream line-stage noise.
- Noise below 200 Hz, above 20 kHz and any final measurement weighting.

The Blencowe constants are historical average-population values; candidate gm/Q-points are based on a third-party Koren model with a material E88CC typical-point mismatch. The transformer model is resistive and does not establish loaded frequency response or low-frequency core margin.

## 8. Engineering disposition

**Classification:** manufacturer specifications / analytical calculation / assumptions / engineering judgment.  
**Status:** proposal only; no transformer, MC loading, ratio switching, tube type or circuit value approved.

The loaded 1:16 configuration is the conservative common candidate for the two cited cartridge examples. The 1:32 configuration remains a possible high-gain option for the Quintet Red but has higher input loading and phono-output level. No final selection is made until transformer frequency response, overload and full noise evidence are available.

## 9. Remaining work

1. Obtain or measure LL1941 equivalent-circuit parameters and loaded frequency response with representative cartridge impedances and the actual secondary load.
2. Complete frequency-dependent cartridge/SUT/RIAA response and low-frequency core-flux checks.
3. Add all remaining stage-resistor and bias/reference noise.
4. Validate the E88CC model over the relevant operating region and obtain representative tube-noise spectra.
5. Complete nonlinear overload/headroom through all four MM stages for the 1:16 and 1:32 cases across the frequency/groove-velocity envelope.
6. Compare the shared filtered PHONO branch with a dedicated rectifier/transformer using ripple and coupling calculations.

No SPICE simulation, transformer measurement, physical noise measurement, qualified safety review or G2 gate closure is claimed.

## 10. Sources

1. Lundahl Transformers, LL1941 manufacturer datasheet: https://www.lundahltransformers.com/wp-content/uploads/datasheets/1941.pdf
2. Lundahl Transformers, Moving Coil Input transformer range: https://www.lundahltransformers.com/moving-coil-input/
3. Denon, DL-103 owner's manual: https://www.denon.com/on/demandware.static/-/Library-Sites-denon_apac_shared/default/dw78e89003/downloads/dl-103-owners-manual-global.pdf
4. Ortofon, MC Quintet Red official product page: https://ortofon.us/products/mc-quintet-red
5. Merlin Blencowe, “Noise in Triodes with Particular Reference to Phono Preamplifiers,” JAES, Vol. 61, No. 11, pp. 911–916, November 2013 (user-supplied PDF; repository binary archive still outstanding).


## Stage-resistor thermal-noise correction — 2026-11-30T23:14:54+02:00

The partial SUT-fed noise totals in Section 5.3 omitted MM stage plate/cathode resistor noise and the 100 kΩ output-load resistor. The follow-on in docs/G2_MM_STAGE_RESISTOR_NOISE_FOLLOWON_REV0_1.md adds 37.7237 µV RMS RSS, updating the partial totals to 122.7671 µV (DL-103 1:16), 97.2597 µV (Quintet Red 1:16) and 115.0648 µV (Quintet Red 1:32). Corresponding partial unweighted ratios are 71.37 dB, 79.26 dB and 82.89 dB. The earlier totals are superseded; these remain incomplete estimates.


## Follower grid-reference resistor correction — 2026-11-30T23:35:00+02:00

The previous SUT-fed partial totals omitted Q2/Q4 1 MΩ follower grid-reference resistor thermal noise. The follow-on in docs/G2_MM_GRID_REFERENCE_NOISE_FOLLOWON_REV0_1.md adds 51.6576 µV RMS RSS, updating the partial totals to 133.1926 µV (DL-103 1:16), 110.1270 µV (Quintet Red 1:16) and 126.1286 µV (Quintet Red 1:32). The corresponding 1 kHz signal / 200 Hz–20 kHz unweighted partial-noise ratios are 70.66 dB, 78.18 dB and 82.09 dB. The prior partial totals are superseded. The real +80 V reference source noise/output impedance remain excluded.


## Applicability after ECC83S Q4 reassessment — 2026-12-01

The earlier rejection of the original ECC83S Q4 was withdrawn after correcting the cathode-follower Vgk calculation. The ECC83S Q4 with its 1 MΩ grid return remains the reference candidate. The original 100 kΩ output-load noise calculation remains an analytical baseline; the proposed 50 kΩ load sensitivity is added below. Neither load is an approved volume-control interface. The actual T-pad resistor network noise is not included.


## Proposed 50 kΩ T-pad input-load sensitivity — 2026-12-01

The complete SUT-fed calculation was repeated with a 50 kΩ resistive output termination, representing the proposed T-pad input load.

### Shared MM/RIAA noise groups

| Noise source | Output contribution |
|---|---:|
| Blencowe four-triode empirical noise | 76.3134 µV RMS |
| N1 RIAA resistor noise | 12.7885 µV RMS |
| Q1–Q4 stage resistor/output termination noise | 37.5410 µV RMS |
| Q2/Q4 1 MΩ grid-reference resistor noise | 51.4074 µV RMS |

### SUT secondary/input network

| Case | SUT source + winding DCR | 47 kΩ load | 1 MΩ grid return | Input-network RSS |
|---|---:|---:|---:|---:|
| DL-103, 1:16 | 77.8639 µV | 37.4278 µV | 8.1153 µV | 86.7726 µV |
| Quintet Red, 1:16 | 43.2540 µV | 9.7978 µV | 2.1279 µV | 44.4008 µV |
| Quintet Red, 1:32 | 69.7883 µV | 28.4076 µV | 6.1601 µV | 75.5999 µV |

### Updated included-source subtotal

| Case | 1 kHz phono signal | Partial output-noise RSS | Partial signal/noise ratio |
|---|---:|---:|---:|
| DL-103, 1:16 | 0.4525 V RMS | 132.5474 µV RMS | 70.67 dB |
| Quintet Red, 1:16 | 0.8889 V RMS | 109.5936 µV RMS | 78.18 dB |
| Quintet Red, 1:32 | 1.5964 V RMS | 125.5176 µV RMS | 82.09 dB |

The 50 kΩ termination changes the modeled signal and noise by similar small amounts; partial S/N is effectively unchanged from the 100 kΩ case. The real T-pad resistor network noise versus attenuation setting, VREF source noise, transformer frequency response/core behavior, tube spread, heater hum, B+ ripple and other omitted sources remain excluded.

The calculation scripts now accept an explicit output-load argument and the integrated MC script prints both 100 kΩ and 50 kΩ cases. The scripts were inspected after editing but have not been executed as files in this runtime. The reported 50 kΩ values were independently recalculated in Python from the stated complex transfer and noise equations. No SPICE noise simulation or physical measurement is claimed.


## Volume-control interface load clarification — 2026-12-01

Cross-check against `docs/G3_VOLUME_CONTROL_COMPARISON.md`, Section 9, identifies the same load-label interpretation error in the 50 kΩ sensitivity case above. The proposed 50 kΩ matched T-pad is preceded by a fixed 50 kΩ series resistor and followed by a 50 kΩ buffer input termination. With all variable T sections bypassed at maximum volume, the SUT/MM phono output therefore sees approximately 100 kΩ (50 kΩ series + 50 kΩ buffer input), before source resistance and parasitics.

Accordingly:
- The 100 kΩ output-load case is the appropriate first-order maximum-volume candidate for the documented interface.
- The 50 kΩ case remains a direct-termination sensitivity calculation only; it is not the load presented by the complete documented T-pad interface at maximum volume.
- The previous description of the 50 kΩ case as representing the T-pad input termination is withdrawn. No tabulated noise values are changed.
- The T-pad ladder's own resistor noise remains code-dependent and is not included in this SUT-fed partial budget; it requires a separate state-dependent network-noise calculation.

This is a cross-document engineering correction, not approval of the T-pad architecture or any phono load.


## Reflected-load correction for the complete MM input interface — 2026-12-01

The Section 4 reflected-load figures of 186.0 Ω and 46.5 Ω were calculated from the external 47 kΩ secondary resistor and transformer winding DCR only. They omitted the 1 MΩ grid-return branch, 2.2 µF coupling capacitor, 50 pF fixed shunt allowance and 31.24 pF E88CC input capacitance that are included in the complex signal/noise model in Sections 3 and 5. This made the load labels inconsistent with the actual modelled interface.

The corrected 1 kHz secondary load is calculated as the parallel combination of the external secondary resistor, 50 pF fixed shunt capacitance, and the series 2.2 µF coupling capacitor plus (1 MΩ || 31.24 pF). Including secondary and primary winding DCR, the cartridge-referred impedance is:

| Connection | Corrected cartridge-referred impedance at 1 kHz |
|---|---:|
| 1:16 | 177.681 − j4.016 Ω (magnitude 177.726 Ω) |
| 1:32 | 44.420 − j1.004 Ω (magnitude 44.432 Ω) |

The 1:16 result remains above the DL-103 ≥100 Ω minimum and Quintet Red >20 Ω minimum. The 1:32 Quintet Red result remains above 20 Ω; the corresponding DL-103 use remains invalid. The 1 kHz signal and noise results in Sections 4–5 do not change because their complex network calculation already included the 1 MΩ grid-return branch and capacitances; only the reflected-load reporting was inconsistent.

The selectable-load E96 networks in `analysis/phono/sut_integrated_partial_noise.py` were also updated to account for the complete MM input network. Corrected nominal external resistor arrangements are: 1:16 40 Ω = 12.1 kΩ || 47 kΩ; 100 Ω = 56.6 kΩ || 47 kΩ; 500 Ω = 147 kΩ with 47 kΩ removed. For 1:32: 40 Ω = 402 kΩ || 47 kΩ; 100 Ω = 116 kΩ with 47 kΩ removed; 500 Ω = 1.24 MΩ with 47 kΩ removed. These are analytical 1 kHz settings, not approved component selections. The 1:32 / 500 Ω case remains materially complex at 1 kHz because of reflected capacitance and requires frequency-dependent verification.

This correction does not change the noise totals or the fixed-47-kΩ output levels. The updated script now reports the complex reflected cartridge load and checks the DL-103 minimum against its real part. No transformer measurement, SPICE simulation or physical test was performed.
