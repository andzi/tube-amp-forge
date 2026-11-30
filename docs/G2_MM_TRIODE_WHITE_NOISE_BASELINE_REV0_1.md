# G2 — MM Triode White-Noise Baseline

**Revision:** 0.1  
**Status:** Analytical screening estimate only; not a complete tube-noise prediction  
**Recorded:** 2026-11-30T22:47:53+02:00 (Europe/Vilnius)  
**Gate:** G2 PHONO MM/MC

## 1. Objective

Estimate the white-noise-only contribution of the four candidate triode sections using an approximate triode equivalent input-noise resistance, then propagate each section's equivalent input noise through the nominal complex MM phono-chain transfer.

This calculation is deliberately separate from measured audio-band tube noise. The prior evidence review found that flicker noise can dominate audio-band noise and that available JJ tube measurements do not match all four candidate operating points.

## 2. Method and assumptions

For a conventional triode, use the approximate equivalent input-noise resistance:

\[
R_{eq}=\frac{2.5}{g_m}
\]

The equivalent white input-noise voltage density at reference temperature is:

\[
e_n=\sqrt{4kT R_{eq}}
=\sqrt{4kT\frac{2.5}{g_m}}
\]

Inputs:
- Boltzmann constant: \(k=1.380649\times10^{-23}\ \mathrm{J/K}\).
- Temperature: \(T=293.15\ \mathrm{K}\).
- \(g_m\): numerical derivative of the existing Koren triode model at each candidate quiescent operating point, using a 1 mV central-difference step.
- Frequency integration: 20 Hz–20 kHz, 100,001 logarithmically spaced points.
- The four grid-equivalent noise sources are treated as mutually uncorrelated.
- Each source is propagated from its own triode grid to the phono output through the nominal frequency-dependent stage and RIAA transfer. The full-chain AC model's corrected loaded-node RIAA reference plane is retained.

This is a conventional white shot-noise equivalent-resistance approximation. It is not a measured resistor physically connected to the grid. It does not include low-frequency flicker noise, gas/grid-current noise, microphonics, heater hum, B+ ripple, tube population spread or excess noise.

## 3. Candidate operating points and calculated white-noise densities

| Triode section | Koren-model \(g_m\) | \(R_{eq}=2.5/g_m\) | Equivalent grid-noise density |
|---|---:|---:|---:|
| E88CC input gain | 4.378 mS | 571.1 Ω | 3.040 nV/√Hz |
| E88CC RIAA follower | 11.143 mS | 224.4 Ω | 1.906 nV/√Hz |
| ECC83S post-RIAA gain | 1.417 mS | 1.764 kΩ | 5.345 nV/√Hz |
| ECC83S final follower | 1.999 mS | 1.251 kΩ | 4.499 nV/√Hz |

The model-derived gm values are calculated at the candidate points, not manufacturer-guaranteed values. The E88CC Koren model has a previously documented material mismatch against JJ typical data.

## 4. Propagated phono-output contributions

| Triode section | Output noise, 20 Hz–20 kHz |
|---|---:|
| E88CC input gain | 33.304 µV RMS |
| E88CC RIAA follower | 1.093 µV RMS |
| ECC83S post-RIAA gain | 49.338 µV RMS |
| ECC83S final follower | 0.619 µV RMS |
| **RSS white-noise-only total** | **59.539 µV RMS** |

The dominant white-noise terms in this approximation are the E88CC input triode and ECC83S post-RIAA gain triode. The result is highly dependent on the approximate \(2.5/g_m\) model and the nominal Koren-derived operating points.

Using \(3/g_m\) instead as a simple model-form sensitivity increases the integrated total by \(\sqrt{3/2.5}\), to **65.222 µV RMS**. This is not a statistical confidence interval; it illustrates sensitivity to the equivalent-resistance coefficient.

## 5. Combined known passive and white-tube baseline

Combining the 59.539 µV RMS white-noise-only tube estimate by RSS with the previously calculated passive input + N1 resistor noise gives:

| Total MM cartridge capacitance | Known passive noise | White-tube baseline | Combined screening total |
|---:|---:|---:|---:|
| 150 pF | 85.403 µV | 59.539 µV | 104.109 µV RMS |
| 200 pF | 86.733 µV | 59.539 µV | 105.204 µV RMS |
| 250 pF | 87.531 µV | 59.539 µV | 105.865 µV RMS |
| 300 pF | 87.977 µV | 59.539 µV | 106.230 µV RMS |

The combined figures are **not** a complete tube-noise floor or S/N result. They combine a theoretical white-only tube approximation with passive resistor thermal noise and still omit flicker, gas/grid-current noise, tube spread, microphonics, heater hum, B+ ripple, pickup/layout coupling and downstream line-stage noise.

## 6. Cross-checks and limitations

- Dimensional check: \(4kTR\) has units V²/Hz; its square root is V/√Hz.
- Independent coefficient sensitivity: replacing 2.5/gm with 3/gm scales all white-noise voltages by \(\sqrt{3/2.5}=1.09545\), giving 65.222 µV RMS total.
- The 1 kHz full-chain gain reference is the corrected +41.412 dB value.
- The integration uses the same nominal small-signal stage transfers as the AC-response analysis; this is not an independent circuit-model validation.
- No Monte Carlo tube variation was performed.
- No SPICE noise analysis, physical tube measurement or prototype test was performed.

## 7. Conclusion and next work

The calculation establishes a reproducible **white-noise-only baseline** of approximately 59.5 µV RMS at the phono output under the stated model. It does not resolve the audio-band flicker contribution and must not be presented as the expected real tube noise.

Next: obtain and review the full AES triode-noise paper, then determine whether its empirical model is applicable to the candidate operating currents and tube types. If it is not, characterize representative tubes at the actual operating points with frequency-resolved measurements. Only after that can a defensible total MM noise spectrum and S/N assessment be made.

No tube, topology, operating point, noise target or circuit value is approved by this note.
