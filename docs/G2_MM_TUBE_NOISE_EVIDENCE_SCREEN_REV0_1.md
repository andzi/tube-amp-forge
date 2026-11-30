# G2 — MM Triode Noise Evidence and Model Limits

**Revision:** 0.1  
**Status:** Source review and applicability screen; no tube-noise prediction  
**Recorded:** 2026-11-30T22:47:53+02:00 (Europe/Vilnius)  
**Gate:** G2 PHONO MM/MC

## 1. Objective

Determine whether the currently available manufacturer data and published measurements support a quantitative audio-band noise model for the candidate E88CC and ECC83S stages. Do not infer an audio-band noise spectrum from DC Koren parameters or RF noise specifications.

## 2. Evidence reviewed

### 2.1 JJ E88CC manufacturer datasheet

JJ's E88CC datasheet gives typical characteristics at Ua = 90 V, Ug = −1.3 V and Ia = 15 mA, including S = 12.5 mA/V and Ri = 2.6 kΩ. The datasheet also lists an equivalent noise resistance of 300 Ω and noise figure of 4.6 dB, but explicitly associates these with 45 MHz and 200 MHz respectively, in a cascode circuit adapted for minimum noise. These are RF conditions, not an audio-band noise specification for the present common-cathode stage.

**Disposition:** Do not use the 300 Ω or 4.6 dB figures as an audio-band noise model.

Source: JJ Electronic, *E88CC / 6922 RF Double Triode* datasheet, 2 pages, manufacturer-hosted PDF: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf

### 2.2 Published audio-band triode measurements

Tavish Design reports measured input-referred noise over 30 Hz–8 kHz, with regulated DC heater and plate supplies and a spectrum check for power-line harmonics. Its table reports:
- JJ E88CC: 13 tubes / 16 sections, 5.3 mA cathode current, average gain 23.2 V/V, 0.790 µV RMS average input-referred noise, sample standard deviation 0.285 µV; five high-noise sections were discarded.
- JJ ECC83S / 12AX7: 6 tubes / 12 sections, 1.45 mA cathode current, average gain 60.6 V/V, 0.587 µV RMS average input-referred noise, sample standard deviation 0.063 µV.

The measurement method uses a 100× amplifier and a 30 Hz–8 kHz C-weighting/bandpass filter. The input-referred result is measured RMS noise divided by measured gain; the 390 Ω source resistor is not subtracted from the tabulated input-referred value. The author states that the measurement captures white, 1/f and other inherent device noise in the stated band, but does not assess AC-heater hum susceptibility.

Applicability limits:
- The E88CC test current (5.3 mA) differs materially from the candidate input triode (about 1.63 mA) and from the RIAA follower (about 12.0 mA).
- The ECC83S test current (1.45 mA) is not identical to the candidate post-RIAA stage (about 0.70 mA) or final follower (about 2.01 mA).
- The reported bandwidth is 30 Hz–8 kHz, not 20 Hz–20 kHz; no frequency-resolved noise PSD is supplied in the page.
- Sample counts are modest; the E88CC table excludes five high-noise sections. These data are not guaranteed production limits.
- Different gain, source impedance, bias, loading, heater conditions and test fixture prevent direct transfer of the tabulated RMS numbers to the project circuit.

**Disposition:** Use as evidence that real audio-band tube noise includes significant sample spread and cannot be inferred from gm alone. Do not use the tabulated values as a prediction or acceptance limit for this design.

Source: Tavish Design, *Audio Tube Noise Measurements*, page states table current as of 2020-07-22 and describes its method and limitations: https://tavishdesign.com/pages/audio-tube-noise-measurments

### 2.3 Peer-reviewed triode-noise research

Merlin Blencowe, “Noise in Triodes with Particular Reference to Phono Preamplifiers,” *Journal of the Audio Engineering Society*, vol. 61, no. 11, pp. 911–916, 2013-11, reports measurements of several audio triodes under typical operating conditions. Its abstract states that audio-band noise was dominated by flicker effect in most cases and that equivalent input-noise voltage depends on operating current, with a tube-type-dependent optimum.

**Disposition:** This directly cautions against treating the white shot-noise equivalent-resistance approximation as a complete 20 Hz–20 kHz tube-noise model. Full paper and detailed data must be obtained and reviewed before applying any proposed empirical formula.

Source: AES E-Library record: https://aes.org/publications/elibrary/elibrary-page/?id=17071

## 3. What can and cannot be calculated now

A conventional triode white-noise approximation sometimes represents cathode/plate shot noise by an equivalent input resistance proportional to 1/gm (common approximations are around 2.5/gm to 3/gm, depending on assumptions and source). This can be used as a clearly labelled white-noise baseline only after gm is taken at the actual operating point.

It cannot, by itself:
- represent the measured low-frequency 1/f/flicker contribution;
- represent gas/grid-current noise, microphonics or heater hum;
- establish a tube-to-tube distribution or production worst case;
- be extended to a full-band RMS result without a defensible spectral model and integration conditions.

The JJ RF noise data are not an acceptable substitute. The third-party Koren model used for DC operating points contains no validated noise parameters.

## 4. Required next evidence

1. Obtain and review the full Blencowe AES paper, including its equations, test circuits, operating points and measured frequency dependence.
2. Seek frequency-resolved 20 Hz–20 kHz noise data for JJ E88CC and ECC83S at operating points close to the candidate circuit. If unavailable, define a controlled tube-characterization measurement plan with a competent laboratory.
3. Keep the existing resistor-only output-noise result separate from all tube-noise estimates.
4. Calculate a white shot-noise baseline from the actual stage gm values, clearly separated from flicker and measured-noise evidence.
5. Only then combine uncorrelated source spectra through the full complex chain. Do not combine integrated RMS values from mismatched bandwidths as if they were a complete noise floor.

## 5. Conclusion

**No defensible complete audio-band tube-noise spectrum is currently available for the candidate operating points.** The current passive resistor calculations remain valid within their stated assumptions, but they are not a complete MM noise or S/N result. No tube-noise number, noise target, circuit value or architecture is approved by this note.

No SPICE noise simulation or physical measurement was performed.
