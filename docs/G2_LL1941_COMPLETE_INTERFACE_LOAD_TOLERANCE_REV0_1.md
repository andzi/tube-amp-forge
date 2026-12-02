# G2 — LL1941 Complete MM-Interface Load Resistor Tolerance Screen

**Revision:** 0.1  
**Recorded:** 2026-12-01  
**Status:** Deterministic analytical tolerance screen; resistor choices remain proposals  
**Gate:** G2 PHONO MM/MC — OPEN  
**Calculation:** `analysis/phono/ll1941_complete_interface_load_tolerance.py`

## 1. Objective

Calculate how ±1% and ±5% external secondary-load resistor tolerances affect the actual 1 kHz cartridge-referred impedance when the complete MM input interface is included. This replaces the earlier resistive-only tolerance screen for the corrected E96 arrangements.

## 2. Inputs

- LL1941 primary DCR: 1.6 Ω at 1:16; 0.4 Ω at 1:32.
- LL1941 secondary DCR: 210 Ω.
- Fixed secondary shunt: 50 pF.
- Coupling to the MM grid: 2.2 µF.
- MM grid return: 1 MΩ.
- E88CC input Miller capacitance: 31.24 pF.
- Evaluation frequency: 1 kHz.

The capacitance and MM input values are current candidate assumptions, not measurements or approved requirements. Winding DCR is held at nominal because manufacturer tolerance is not established in this screen.

The calculation applies the same tolerance factor simultaneously to all external secondary-load resistors in each selected network. Fixed grid return and capacitance values are not varied.

## 3. Corrected nominal E96 arrangements and complex loads

| Ratio / target | External resistor arrangement | Nominal cartridge-referred impedance at 1 kHz |
|---|---|---:|
| 1:16 / 40 Ω | 12.1 kΩ ∥ 47 kΩ | 39.650 − j0.181 Ω |
| 1:16 / 100 Ω | 59 kΩ ∥ 47 kΩ | 101.987 − j1.296 Ω |
| 1:16 / 500 Ω | 147 kΩ; 47 kΩ removed | 500.915 − j32.616 Ω |
| 1:32 / 40 Ω | 402 kΩ ∥ 47 kΩ | 40.023 − j0.813 Ω |
| 1:32 / 100 Ω | 116 kΩ; 47 kΩ removed | 101.827 − j5.371 Ω |
| 1:32 / 500 Ω | 1.24 MΩ; 47 kΩ removed | 501.226 − j141.481 Ω |

The 1:32 / 500 Ω case has significant capacitive reactance at 1 kHz and must not be represented as a purely resistive 500 Ω load.

## 4. Deterministic resistor-only tolerance corners

| Ratio / target | Nominal real(Z) | Real(Z), ±1% resistors | Real(Z), ±5% resistors |
|---|---:|---:|---:|
| 1:16 / 40 Ω | 39.650 Ω | 39.281–40.018 Ω | 37.805–41.493 Ω |
| 1:16 / 100 Ω | 101.987 Ω | 101.017–102.957 Ω | 97.131–106.831 Ω |
| 1:16 / 500 Ω | 500.915 Ω | 496.600–505.218 Ω | 479.219–522.311 Ω |
| 1:32 / 40 Ω | 40.023 Ω | 39.645–40.401 Ω | 38.129–41.909 Ω |
| 1:32 / 100 Ω | 101.827 Ω | 100.924–102.728 Ω | 97.292–106.311 Ω |
| 1:32 / 500 Ω | 501.226 Ω | 499.310–503.118 Ω | 491.381–510.444 Ω |

These are deterministic common-corner results for external load resistors only. The table reports the real part of the cartridge-referred impedance; the imaginary component is frequency-dependent and is not included in the percentage tolerance figure.

For the 1:32 / 500 Ω case, the magnitude ranges differ materially from the real-part ranges because of the −j141 Ω nominal component. A final load specification must define whether cartridge loading is controlled by real part, magnitude, or a complex impedance envelope over frequency.

## 5. Cross-check

The results were independently evaluated using:
1. Direct series/parallel complex impedance reduction.
2. A two-node nodal-admittance solution at the transformer-secondary and MM-grid nodes.

The two methods agreed within 2.5 × 10⁻⁷ Ω for the nominal E96 cases. The resistor-tolerance corner results were calculated by applying common low/high resistor factors and recomputing the complex network.

## 6. Limitations

Not varied:
- LL1941 primary and secondary DCR tolerances;
- relay contact resistance and wiring resistance;
- capacitor tolerance, temperature coefficient and dielectric loss;
- actual E88CC Miller-capacitance spread;
- cartridge complex impedance and cable capacitance;
- transformer leakage/magnetizing inductance and distributed capacitance;
- temperature, aging and measurement uncertainty.

This is not a statistical yield estimate, transformer response simulation, noise result or overload result.

## 7. Engineering disposition

- The corrected 59 kΩ / 47 kΩ (1:16) and 116 kΩ (1:32) 100 Ω settings produce nominal real loads above the DL-103's ≥100 Ω minimum; the resistor-only ±1% corners remain above 100 Ω. Winding DCR, relay-contact and layout tolerances remain unassessed.
- The 1:32 / 100 Ω network's ±1% real-load range remains above 100 Ω in this model, but its capacitive component and omitted winding/contact tolerances still require review.
- The 40 Ω settings remain invalid for DL-103 but are above the Quintet Red >20 Ω minimum.
- The 500 Ω settings are nominally close in real part, but especially the 1:32 configuration is significantly complex at 1 kHz.
- No resistor value, tolerance grade, ratio or load is approved.

## 8. Next work

1. Reconcile the DL-103 ≥100 Ω requirement with a robust worst-case load including resistor, DCR, relay-contact and temperature tolerances.
2. Sweep complex cartridge-referred impedance over 20 Hz–20 kHz and the actual MM input/cable capacitance envelope.
3. Re-run the integrated SUT noise and overload analysis using the corrected E96 networks.
4. Include measured LL1941 loaded response and actual winding DCR when available.

No SPICE simulation, physical transformer measurement, hardware test, requirements change or G2 gate closure is claimed.


## 9. Winding-DCR temperature/tolerance and broadband complex-load extension — 2026-12-02

### Assumptions added

The LL1941 winding-DCR tolerance is not established by the available manufacturer data. To bound sensitivity without promoting an unknown tolerance to a specification, this extension assumes:
- ±10% DCR tolerance at a 20 °C reference temperature (engineering stress assumption only);
- copper temperature coefficient 0.00393 K⁻¹;
- winding copper temperature range 0–60 °C (assumed envelope, not measured);
- external load resistor common-corner tolerance ±1% or ±5%;
- 0 Ω contact resistance for the minimum-load corner. A 1 Ω series contact on the selected secondary resistor branch is evaluated separately.

### 1 kHz minimum-load corner

With external resistors at −1%, DCR at −10% of its 20 °C nominal, and winding temperature at 0 °C:
- 1:16 / 100 Ω: real(Zcart) = **100.604 Ω** at 1 kHz.
- 1:32 / 100 Ω: real(Zcart) = **100.821 Ω** at 1 kHz.

Under the same DCR/temperature assumptions but with −5% external resistors:
- 1:16 / 100 Ω falls to **96.718 Ω**.
- 1:32 / 100 Ω falls to **97.189 Ω**.

Therefore 1% external load resistors are the minimum candidate tolerance grade if the 100 Ω setting is to remain above 100 Ω real part at 1 kHz under this assumed corner. This is not a component release; actual winding DCR must be measured and relay/layout resistance confirmed.

### Frequency-dependent complex load at the minimum corner

| Ratio / target | Zcart at 20 kHz, worst-low corner (Ω) | Magnitude at 20 kHz (Ω) |
|---|---:|---:|
| 1:16 / 40 Ω | 38.530 − j3.518 | 38.690 |
| 1:16 / 100 Ω | 94.478 − j23.832 | 97.438 |
| 1:16 / 500 Ω | 187.033 − j239.971 | 304.249 |
| 1:32 / 40 Ω | 33.977 − j13.668 | 36.623 |
| 1:32 / 100 Ω | 48.270 − j50.234 | 69.667 |
| 1:32 / 500 Ω | 16.984 − j92.729 | 94.271 |

For the nominal 81.24 pF interface, |Zcart| first falls below 100 Ω at approximately:
- 1:16 / 100 Ω: 15.47 kHz;
- 1:32 / 100 Ω: 3.89 kHz;
- 1:32 / 500 Ω: 18.82 kHz.

At the worst-low corner, the 1:16 / 100 Ω crossing moves down to approximately 8.66 kHz and the 1:32 / 100 Ω crossing to 2.83 kHz. This demonstrates that a 100 Ω or 500 Ω label is a nominal 1 kHz resistive target, not a broadband real or magnitude impedance guarantee. The manufacturer's cartridge load recommendation is normally specified as an external resistive load; these complex loads must be assessed against the actual cartridge/transformer frequency response rather than automatically classified as a literal datasheet violation.

### Relay-contact sensitivity

A 1 Ω series contact resistance in the selected secondary resistor branch changes the 1 kHz cartridge-referred real impedance by less than **0.003 Ω** in all six networks. A primary-side series contact resistance adds directly to the cartridge-referred impedance and therefore does not reduce the minimum load. Contact resistance is not the dominant uncertainty in this first-order model; actual relay parts, wiring and measurement remain to be verified.

### Disposition

- Keep 1% external load resistors as the candidate minimum for the 100 Ω settings.
- Do not label 1:32 / 100 Ω or 1:32 / 500 Ω as broadband resistive loads; their high-frequency complex impedance is substantially lower in magnitude.
- The assumed ±10% DCR and 0–60 °C range are sensitivity assumptions, not verified LL1941 specifications. Replace them with measured winding DCR at recorded temperature and measurement uncertainty.
- The 1:16 connection remains the preferred candidate; no load or ratio is approved.


**Copper temperature-coefficient source:** NIST, *Copper Wire Tables*, NBS Circular 31, 4th edition, Section b, p. 7, gives α₂₀ = 0.00393 °C⁻¹ for standard annealed copper of 100% IACS conductivity. <https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular31e4.pdf>. The actual LL1941 winding material/conductivity is not documented here; applying this coefficient to the transformer windings remains an engineering assumption.


## 10. Follow-on status — 2026-12-02

The original follow-on items have advanced as follows:
1. **DCR/contact/temperature tolerance:** analytical sensitivity is now included in Section 9, but actual LL1941 winding DCR, winding temperature and relay contact resistance still require measurement/part data.
2. **Complex impedance over frequency:** the nominal 81.24 pF interface is swept in `docs/G2_LL1941_FREQUENCY_DEPENDENT_LOAD_SWEEP_REV0_1.md`; 150 pF and 300 pF total-capacitance stress envelopes are included. Actual cable/MM input capacitance remains unmeasured.
3. **Corrected E96 noise and overload:** see `docs/G2_LL1941_E96_SELECTABLE_LOAD_PARTIAL_NOISE_REV0_1.md`, `docs/G2_LL1941_E96_SELECTABLE_LOAD_Q1_Q2_HEADROOM_REV0_1.md` and `docs/G2_MM_FULL_CHAIN_SELECTABLE_LOAD_1KHZ_SCREEN_REV0_1.md`.
4. **Measured LL1941 loaded response:** remains open and requires an actual transformer measurement under the specified load, ratio, level, frequency and temperature conditions.

The analytical follow-ons do not close G2. No physical transformer test or hardware safety review has been performed.


## 11. Correction — compensated 49.3 kΩ MM input resistor (2026-12-02)

**Supersession:** The resistor networks and tolerance results in Sections 3–4 and the 1:16/1:32 low-load cases in Section 9 used a 47 kΩ external resistor. The actual MM input candidate uses 49.3 kΩ in parallel with the 1 MΩ grid-return branch through 2.2 µF, giving approximately 47 kΩ effective termination at 1 kHz. The external resistor in the complete-interface model must therefore be 49.3 kΩ, not 47 kΩ.

Corrected network definitions:
- 1:16 / 40 Ω: 49.3 kΩ ∥ 12.1 kΩ.
- 1:16 / 100 Ω: 49.3 kΩ ∥ 59.0 kΩ.
- 1:16 / 500 Ω: 147 kΩ; 49.3 kΩ removed.
- 1:32 / 40 Ω: 49.3 kΩ ∥ 287 kΩ.
- 1:32 / 100 Ω: 116 kΩ; 49.3 kΩ removed.
- 1:32 / 500 Ω: 1.24 MΩ; 49.3 kΩ removed.

### Corrected 1 kHz resistor-only tolerance corners

| Ratio / label | Nominal real(Z) | ±1% resistor range | ±5% resistor range |
|---|---:|---:|---:|
| 1:16 / 40 Ω | 40.005 Ω | 39.633–40.377 Ω | 38.143–41.865 Ω |
| 1:16 / 100 Ω | 104.571 Ω | 103.577–105.566 Ω | 99.593–109.537 Ω |
| 1:16 / 500 Ω | 500.915 Ω | 496.600–505.218 Ω | 479.219–522.311 Ω |
| 1:32 / 40 Ω | 40.016 Ω | 39.638–40.394 Ω | 38.123–41.902 Ω |
| 1:32 / 100 Ω | 101.827 Ω | 100.924–102.728 Ω | 97.292–106.311 Ω |
| 1:32 / 500 Ω | 501.226 Ω | 499.310–503.118 Ω | 491.381–510.444 Ω |

### Corrected DCR/temperature stress corner

Using the same explicit sensitivity assumptions as Section 9 (winding DCR −10% at 20 °C, copper coefficient 0.00393 K⁻¹, winding temperature 0 °C, external resistors −1%):
- 1:16 / 100 Ω: 103.163 Ω real at 1 kHz.
- 1:32 / 100 Ω: 100.821 Ω real at 1 kHz.

The 1:16 / 100 Ω candidate therefore retains 3.163 Ω margin over the DL-103's 100 Ω minimum in this assumed 1 kHz corner. The ±5% resistor corner falls below 100 Ω; 1% is the minimum candidate tolerance grade under this model. This does not establish a component release because actual winding DCR, relay contact, parasitic and measurement uncertainties remain unresolved.

At the corrected 1:16 / 100 Ω worst-low corner, the 20 kHz impedance is approximately 96.570 − j25.004 Ω (|Z| = 99.754 Ω). This complex high-frequency value is not directly equivalent to the cartridge manufacturer's nominal resistive-load recommendation.

The corrected script is analysis/phono/ll1941_complete_interface_load_tolerance.py. All values remain deterministic analytical calculations, not measured transformer data or statistical yield estimates. No SPICE, physical test or G2 gate closure is claimed.
