# G2 — LL1941 Corrected E96 Selectable-Load MC Partial Noise Screen

**Revision:** 0.1  
**Recorded:** 2026-12-02  
**Status:** Analytical partial-noise comparison; proposal only  
**Gate:** G2 PHONO MM/MC — OPEN  
**Calculation:** `analysis/phono/sut_integrated_partial_noise.py`

## 1. Objective

Extend the integrated LL1941 SUT-fed MC partial-noise calculation to the corrected E96 secondary-load networks using the actual 100 kΩ maximum-volume phono output load. This is the appropriate first-order load for the documented 50 kΩ series + 50 kΩ buffer-input T-pad interface at maximum volume. The 50 kΩ direct termination remains a sensitivity case, not the complete documented interface load.

## 2. Inputs and assumptions

- Corrected complete MM-interface networks from `docs/G2_LL1941_COMPLETE_MM_INTERFACE_LOAD_RECONCILIATION_REV0_1.md`.
- 1:16: 12.1 kΩ ∥ 47 kΩ (40 Ω), 59 kΩ ∥ 47 kΩ (100 Ω), 147 kΩ with 47 kΩ removed (500 Ω).
- 1:32: 402 kΩ ∥ 47 kΩ (40 Ω), 116 kΩ with 47 kΩ removed (100 Ω), 1.24 MΩ with 47 kΩ removed (500 Ω).
- Complete secondary input: 50 pF fixed shunt, 2.2 µF coupling capacitor, 1 MΩ grid return and 31.24 pF E88CC input-capacitance estimate.
- LL1941 winding DCR: primary 1.6 Ω / 0.4 Ω and secondary 210 Ω for 1:16 / 1:32.
- Cartridge source proxies: DL-103 40 Ω, 0.300 mV RMS; Quintet Red 7 Ω, 0.500 mV RMS.
- Temperature 293.15 K; bandwidth 200 Hz–20 kHz; 100,001 logarithmically spaced points.
- The common MM/RIAA terms are the existing 100 kΩ output-load analytical estimates: Blencowe tube noise 76.6849 µV RMS; stage-resistor/output-load noise 37.7237 µV; follower grid-reference resistor noise 51.6576 µV; N1 resistor noise 12.8508 µV. Their RSS is 100.6842 µV RMS.

The DL-103 40 Ω rows are sensitivity only and violate the manufacturer's ≥100 Ω recommended load. The 1:32 ratio remains conditional because the LL1941 manufacturer low-frequency response condition is published only for 1:16.

## 3. Method

The SUT Thevenin resistance is `Rth = n²(Rc + Rp) + Rs`. The open-circuit secondary signal is `Voc = n Vcart`. At each frequency, the secondary node and MM grid node are solved as a two-node complex admittance network. The thermal noise of the SUT source resistance, external secondary resistor and 1 MΩ grid return is propagated through that network and the existing full MM/RIAA transfer to the phono output. The three input-network noise terms are RSS-combined with the four common MM/RIAA noise groups.

The 1 kHz signal is calculated with the same complete secondary interface and the 100 kΩ output-load small-signal chain transfer. Partial S/N is the 1 kHz signal divided by the unweighted 200 Hz–20 kHz partial noise subtotal; it is not a compliance result.

## 4. Corrected selectable-load results

All noise values are output-referred, integrated over 200 Hz–20 kHz, and expressed in µV RMS.

| Cartridge | Ratio | Load | SUT source + winding noise | External load noise | 1 MΩ grid noise | Input-network RSS | Partial total RSS | 1 kHz output | Partial S/N |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DL-103* | 1:16 | 40 Ω | 45.43 | 48.26 | 4.74 | 66.44 | 120.63 | 0.2640 V | 66.80 dB |
| DL-103 | 1:16 | 100 Ω | 68.15 | 43.91 | 7.10 | 81.38 | 129.46 | 0.3960 V | 69.71 dB |
| DL-103 | 1:16 | 500 Ω | 89.58 | 24.35 | 9.34 | 93.29 | 137.26 | 0.5206 V | 71.58 dB |
| DL-103* | 1:32 | 40 Ω | 93.60 | 93.04 | 19.09 | 133.35 | 167.09 | 0.5565 V | 70.45 dB |
| DL-103 | 1:32 | 100 Ω | 135.54 | 81.15 | 27.64 | 160.38 | 189.36 | 0.8067 V | 72.59 dB |
| DL-103 | 1:32 | 500 Ω | 176.25 | 32.28 | 35.94 | 182.75 | 208.65 | 1.0504 V | 74.04 dB |
| Quintet Red | 1:16 | 40 Ω | 36.55 | 18.30 | 1.80 | 40.92 | 108.68 | 0.7512 V | 76.79 dB |
| Quintet Red | 1:16 | 100 Ω | 41.84 | 12.70 | 2.06 | 43.78 | 109.79 | 0.8599 V | 77.88 dB |
| Quintet Red | 1:16 | 500 Ω | 44.95 | 5.76 | 2.21 | 45.37 | 110.44 | 0.9239 V | 78.45 dB |
| Quintet Red | 1:32 | 40 Ω | 68.99 | 29.68 | 6.09 | 75.35 | 125.76 | 1.5781 V | 81.97 dB |
| Quintet Red | 1:32 | 100 Ω | 76.56 | 19.84 | 6.76 | 79.37 | 128.21 | 1.7513 V | 82.71 dB |
| Quintet Red | 1:32 | 500 Ω | 81.15 | 6.43 | 7.16 | 81.72 | 129.67 | 1.8564 V | 83.12 dB |

*DL-103 40 Ω cases are not acceptable operating settings.

## 5. Cross-checks

1. Recomputed the fixed 47 kΩ baseline at 100 kΩ output load. The DL-103 1:16 input-network contributions reproduce 78.2429 / 37.6100 / 8.1548 µV, input RSS 87.1950 µV, total partial noise 133.1926 µV, 1 kHz signal 0.454734 V and partial S/N 70.6655 dB. This matches the existing baseline report.
2. Quintet Red 1:16 baseline reproduces 43.4645 / 9.8455 / 2.1383 µV, total partial noise 110.1271 µV and partial S/N 78.1816 dB.
3. Quintet Red 1:32 baseline reproduces 70.1279 / 28.5459 / 6.1900 µV, total partial noise 126.1286 µV and partial S/N 82.0888 dB.
4. The selectable E96 networks use the corrected 59 kΩ / 47 kΩ 1:16 100 Ω arrangement, not the superseded 56.6 kΩ value.

The numerical calculations were independently evaluated in the analysis runtime using the same two-node source/load/grid noise equations and 100,001-point logarithmic integration. The committed integrated script was updated to print the 100 kΩ selectable sweep; it was not executed from a repository checkout in this runtime.

## 6. Interpretation

- For the DL-103, increasing load from 100 Ω to 500 Ω raises both signal and SUT source noise. The partial S/N rises modestly, but 500 Ω also raises phono output and overload demand; noise alone does not select the load.
- For the Quintet Red, the 1:32 ratio gives higher modeled partial S/N, but also raises the 1 kHz output level and the 5× full-chain overload burden documented in `docs/G2_MM_FULL_CHAIN_SELECTABLE_LOAD_1KHZ_SCREEN_REV0_1.md`.
- The 1:16 Quintet Red cases have lower input-network noise and lower output drive than 1:32. The 100 Ω / 500 Ω differences in partial S/N are modest.
- No load or transformer ratio is selected by this noise screen.

## 7. Limitations

This remains an incomplete analytical noise budget. It excludes transformer core/magnetic pickup, hum, heater coupling, B+ ripple, VREF source noise/output impedance, remaining parasitic and grid-stopper noise, cartridge impedance variation with frequency, cartridge shot/noise behavior, transformer Lm/leakage/distributed capacitance and tube-to-tube noise variation. The Blencowe tube-noise model is historical empirical evidence, not JJ-specific noise characterization. The E88CC model mismatch remains material.

The S/N values are unweighted and limited to 200 Hz–20 kHz; they are not complete phono S/N predictions and are not compared against an approved PHONO S/N requirement. No SPICE noise simulation, physical noise measurement, transformer test, ratio/load approval or G2 gate closure is claimed.


## 8. Correction — actual 49.3 kΩ connector resistor (2026-12-02)

**Supersession:** The E96 low-load networks in Sections 2 and 4 and the corresponding noise rows in Section 4 used a 47 kΩ external resistor while also including the 1 MΩ grid-return branch. The actual MM input candidate uses 49.3 kΩ at the common phono input node; with the coupled 1 MΩ grid-return branch this gives approximately 47 kΩ effective termination at 1 kHz. The integrated MC noise script and load cases have been corrected accordingly.

Corrected networks:
- 1:16: 12.1 kΩ ∥ 49.3 kΩ (40 Ω label); 59 kΩ ∥ 49.3 kΩ (100 Ω label); 147 kΩ with 49.3 kΩ removed (500 Ω label).
- 1:32: 287 kΩ ∥ 49.3 kΩ (40 Ω label); 116 kΩ with 49.3 kΩ removed (100 Ω label); 1.24 MΩ with 49.3 kΩ removed (500 Ω label).

### Corrected 100 kΩ Q4-load results

| Cartridge | Ratio | Load label | SUT source + winding noise | External load noise | 1 MΩ grid noise | Input-network RSS | Partial total RSS | 1 kHz output | Partial S/N |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DL-103* | 1:16 | 40 Ω | 45.66 | 48.27 | 4.76 | 66.61 | 120.72 | 0.2653 V | 66.84 dB |
| DL-103 | 1:16 | 100 Ω | 68.67 | 43.66 | 7.16 | 81.69 | 129.65 | 0.3991 V | 69.77 dB |
| DL-103 | 1:16 | 500 Ω | 89.58 | 24.35 | 9.34 | 93.29 | 137.26 | 0.5206 V | 71.58 dB |
| DL-103* | 1:32 | 40 Ω | 93.59 | 93.04 | 19.09 | 133.34 | 167.08 | 0.5564 V | 70.45 dB |
| DL-103 | 1:32 | 100 Ω | 135.54 | 81.15 | 27.64 | 160.38 | 189.36 | 0.8067 V | 72.59 dB |
| DL-103 | 1:32 | 500 Ω | 176.25 | 32.27 | 35.94 | 182.75 | 208.65 | 1.0504 V | 74.04 dB |
| Quintet Red | 1:16 | 40 Ω | 36.62 | 18.25 | 1.80 | 40.95 | 108.69 | 0.7526 V | 76.81 dB |
| Quintet Red | 1:16 | 100 Ω | 41.93 | 12.57 | 2.06 | 43.82 | 109.81 | 0.8618 V | 77.90 dB |
| Quintet Red | 1:16 | 500 Ω | 44.95 | 5.76 | 2.21 | 45.37 | 110.44 | 0.9239 V | 78.45 dB |
| Quintet Red | 1:32 | 40 Ω | 68.99 | 29.68 | 6.09 | 75.35 | 125.76 | 1.5781 V | 81.97 dB |
| Quintet Red | 1:32 | 100 Ω | 76.56 | 19.84 | 6.76 | 79.37 | 128.21 | 1.7513 V | 82.71 dB |
| Quintet Red | 1:32 | 500 Ω | 81.15 | 6.43 | 7.16 | 81.72 | 129.67 | 1.8564 V | 83.12 dB |

*The 40 Ω DL-103 cases are characterization only and are below its manufacturer-recommended minimum load.

The corrected fixed-termination 1:16 DL-103 baseline is 185.845 − j4.400 Ω at 1 kHz, with 78.93 / 37.04 / 8.23 µV input-network noise terms, 87.58 µV input-network RSS, 133.44 µV partial total noise and 0.4587 V 1 kHz phono output. The corresponding Quintet Red 1:16 baseline gives 44.67 µV input-network RSS, 110.15 µV partial total and 0.8953 V output. These replace the old fixed-47-kΩ cross-check values.

The common MM/RIAA noise groups remain unchanged because their calculation is downstream of the input-load network. The corrected selectable-load values were independently re-evaluated in the analysis runtime using the same two-node source/load/grid noise equations, 100,001 logarithmic points over 200 Hz–20 kHz, and the same 100 kΩ Q4 output transfer. This is a calculation cross-check, not execution of the committed script from a repository checkout.

The conclusions are unchanged: 500 Ω modestly improves the partial S/N but raises signal level and overload demand; this partial noise model does not select a load. No physical noise measurement, SPICE simulation or G2 gate closure is claimed.
