# G2/G3 — Integrated MC Phono + Pre-Output Partial Noise Estimate

**Revision:** 0.1  
**Recorded:** 2026-12-02  
**Status:** Cross-stage partial analytical noise estimate; not PERF-006 verification  
**Affected requirements:** PH-003, PERF-006; G2/G3 interface  
**Calculation:** `analysis/phono/g2_g3_integrated_mc_preoutput_partial_noise.py`

## 1. Objective

Combine the corrected LL1941/MM phono partial-noise estimate with the existing maximum-volume T-pad + E88CC buffer + passive tone network + D-026 pre-output partial-noise model at one reference plane: the internal D-026 output node. This identifies whether the phono stage or downstream line/control chain dominates the modeled partial noise when an MC cartridge is connected.

## 2. Reference plane and assumptions

- Phono output load: 100 kΩ, corresponding to the fixed 50 kΩ series resistor plus 50 kΩ E88CC buffer input termination at maximum volume.
- Phono noise: corrected E96 load values from `docs/G2_LL1941_E96_SELECTABLE_LOAD_PARTIAL_NOISE_REV0_1.md`; 200 Hz–20 kHz unweighted.
- T-pad maximum-volume gain: 0.5.
- E88CC buffer gain: 0.959813.
- Tone-network + D-026 MNA gain from the buffer-output Thevenin source to the internal D-026 output at 1 kHz: +16.0834 dB (6.37045 V/V).
- Combined 1 kHz phono-output to D-026-output gain: 0.5 × 0.959813 × 6.37045 = **3.05722 V/V** (+9.7065 dB).
- G3 pre-output partial noise at the D-026 output: 30.0767 µV RMS nominal and 33.3796 µV RMS stress, unweighted 200 Hz–20 kHz. These include the T-pad, E88CC buffer, tone-network and D-026 modeled sources.
- Noise sources are treated as mutually uncorrelated and RSS-combined.

The combined tone/D-026 MNA response at flat tone varies from −0.2376 dB to +0.1055 dB relative to 1 kHz over 10 Hz–50 kHz. This envelope is used to bound the phono-noise transfer; no full frequency-by-frequency joint spectrum propagation is claimed in this report.

## 3. Results

Noise values are unweighted 200 Hz–20 kHz, output-referred to the internal D-026 output. The partial S/N is the 1 kHz signal at that same reference plane divided by the nominal combined partial noise. It is not a compliance result.

| Cartridge | Ratio | Load | Phono partial noise (µV) | Phono noise at D-026 (µV) | Combined nominal (µV) | Combined stress (µV) | Partial S/N |
|---|---:|---:|---:|---:|---:|---:|---:|
| DL-103* | 1:16 | 40 Ω | 120.63 | 367.01 | 368.24 | 368.53 | 66.77 dB |
| DL-103 | 1:16 | 100 Ω | 129.46 | 393.87 | 395.01 | 395.28 | 69.69 dB |
| DL-103 | 1:16 | 500 Ω | 137.26 | 417.61 | 418.69 | 418.94 | 71.56 dB |
| DL-103* | 1:32 | 40 Ω | 167.09 | 508.35 | 509.24 | 509.45 | 70.43 dB |
| DL-103 | 1:32 | 100 Ω | 189.36 | 576.12 | 576.91 | 577.09 | 72.58 dB |
| DL-103 | 1:32 | 500 Ω | 208.65 | 634.81 | 635.52 | 635.68 | 74.03 dB |
| Quintet Red | 1:16 | 40 Ω | 108.68 | 330.65 | 332.01 | 332.33 | 76.76 dB |
| Quintet Red | 1:16 | 100 Ω | 109.79 | 334.02 | 335.37 | 335.69 | 77.84 dB |
| Quintet Red | 1:16 | 500 Ω | 110.44 | 335.99 | 337.34 | 337.65 | 78.42 dB |
| Quintet Red | 1:32 | 40 Ω | 125.76 | 382.60 | 383.78 | 384.06 | 81.95 dB |
| Quintet Red | 1:32 | 100 Ω | 128.21 | 390.06 | 391.22 | 391.49 | 82.68 dB |
| Quintet Red | 1:32 | 500 Ω | 129.67 | 394.52 | 395.66 | 395.93 | 83.09 dB |

*The 40 Ω DL-103 rows are sensitivity only and violate the manufacturer's ≥100 Ω recommended load.

For the MNA response envelope and the nominal/stress G3 partial-noise scenarios, the combined D-026 partial-noise bounds span approximately 323–644 µV RMS across the cases. The exact case-specific lower/upper values are printed by the reproduction script; the global combined bound is approximately 323–644 µV RMS.

## 4. Interpretation

1. The modeled phono partial noise dominates the G3 pre-output partial noise after propagation to the D-026 output. The G3 contribution changes the combined RSS only modestly in these cartridge-connected cases.
2. The 1:32 DL-103 configurations have higher modeled noise voltage, but also higher signal level; the partial S/N ratio alone does not justify the ratio because low-frequency transformer performance and overload remain unresolved.
3. The Quintet Red 1:16 cases have the lowest modeled D-026-referred noise among the cartridge/load cases shown, with only modest partial S/N change from 40 to 500 Ω.
4. This is not the system's shorted-input PERF-006 noise measurement. The cartridge's source-resistance thermal noise is included, the output plane is internal D-026, and RCA/XLR output-stage noise is omitted.

## 5. Limitations

- Uses a 1 kHz scalar transfer for the phono-to-D-026 propagation and a conservative full-band MNA gain envelope, rather than jointly propagating every individual phono PSD through the full frequency-dependent G3 MNA.
- The G2 phono partial budget excludes transformer magnetic pickup/core loss, hum, heater coupling, B+ ripple, VREF source noise, residual parasitics and actual tube noise spread.
- The G3 pre-output partial excludes ECC83/E88CC tube spread, wiper/contact noise, PSU/heater/layout noise and RCA/XLR output-stage noise.
- No A-weighted combined result is claimed because the phono output-noise spectra were not jointly weighted and integrated with the downstream MNA.
- No input-short PERF-006 calculation, full system S/N result, SPICE noise simulation, physical measurement or safety review is claimed.

**Disposition:** useful cross-stage partial noise estimate only. Next calculate the exact frequency-dependent joint noise transfer, include RCA/XLR output-stage noise and repeat the specified input-short PERF-006 measurement model. No requirement verification or gate closure is claimed.

## 6. Correction — compensated 49.3 kΩ input termination (2026-12-02)

The affected Section 3 noise rows used the former 47 kΩ external-resistor MC network. The actual MM/MC input uses 49.3 kΩ with the coupled 1 MΩ grid-return branch, producing approximately 47 kΩ effective termination at 1 kHz. The G2 MC partial-noise model and its E96 load branches have been corrected.

| Cartridge | Ratio | Load | Corrected phono partial noise (µV) | Phono noise at D-026 (µV) | Combined nominal (µV) | Combined stress (µV) | Partial S/N |
|---|---:|---:|---:|---:|---:|---:|---:|
| DL-103 | 1:16 | 100 Ω | 129.65 | 396.38 | 397.52 | 397.78 | 69.74 dB |
| Quintet Red | 1:16 | 40 Ω | 108.69 | 332.30 | 333.66 | 333.98 | 76.77 dB |
| Quintet Red | 1:16 | 100 Ω | 109.81 | 335.71 | 337.05 | 337.36 | 77.86 dB |
| Quintet Red | 1:32 | 40 Ω | 125.76 | 384.46 | 385.64 | 385.91 | 81.95 dB |

The remaining load rows are unchanged. These corrected values use the same scalar phono-to-D-026 transfer and common G3 noise groups as Section 2; they remain partial unweighted estimates, not PERF-006 verification. No joint frequency-dependent PSD propagation, SPICE noise simulation or physical measurement is claimed.
