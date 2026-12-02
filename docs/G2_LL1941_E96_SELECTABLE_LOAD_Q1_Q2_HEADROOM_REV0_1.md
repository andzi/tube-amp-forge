# G2 — LL1941 Corrected E96-Load Q1/Q2 Overload Screen

**Revision:** 0.1  
**Recorded:** 2026-12-02  
**Status:** Analytical 1 kHz quasi-static screen; proposal only  
**Gate:** G2 PHONO MM/MC — OPEN  
**Calculation:** `analysis/phono/e88cc_mm_selectable_load_headroom.py`

## 1. Objective

Recalculate the first two E88CC MM stages' 1 kHz signal/headroom screen using the corrected complete-MM-interface E96 secondary-load networks. The former overload report used fixed-47-kΩ loaded signals and did not calculate each selectable E96 load case. This report supersedes the old fixed-load figures wherever the selectable network is being discussed; it does not replace the full-chain Q3/Q4 overload review.

## 2. Inputs and evidence

- LL1941 ideal turns ratios: 1:16 and 1:32.
- Primary/secondary winding DCR: 1.6 Ω / 210 Ω at 1:16; 0.4 Ω / 210 Ω at 1:32.
- Cartridge source proxies and 1 kHz outputs: DL-103 40 Ω and 0.300 mV RMS; Quintet Red 7 Ω and 0.500 mV RMS.
- Complete secondary interface: external selected load, 50 pF fixed shunt, 2.2 µF coupling capacitor, 1 MΩ grid return and 31.24 pF E88CC input capacitance.
- Corrected external arrangements: 1:16 = 12.1 kΩ ∥ 47 kΩ / 59 kΩ ∥ 47 kΩ / 147 kΩ with 47 kΩ removed; 1:32 = 402 kΩ ∥ 47 kΩ / 116 kΩ / 1.24 MΩ, with 47 kΩ removed for the final two.
- Stress multiplier: 5× the stated cartridge 1 kHz output. This remains an engineering stress assumption, not an approved groove-velocity requirement.
- Q1/Q2 phase-resolved Koren model and operating points are inherited from `analysis/phono/e88cc_mm_two_stage_headroom.py`. The 8192-phase solver is used.

The cartridge impedances are frequency-independent resistive proxies. Manufacturer cartridge load recommendations are checked separately; the DL-103 40 Ω cases are characterization only.

## 3. Method

The SUT Thevenin resistance and open-circuit secondary voltage are:

`Rth = n²(Rc + Rp) + Rs`, `Voc = n Vcart`.

The secondary network is evaluated as a two-node admittance system with the complete coupling/grid branch. The resulting 1 kHz E88CC Q1 grid signal is multiplied by 5 and passed to the existing quasi-static Q1/Q2 solver. Q1 and Q2 instantaneous Vgk are evaluated from the solved plate/cathode states, including cathode-follower tracking at Q2.

This does not include Q3/Q4, RIAA frequency-dependent gain, LL1941 magnetizing/leakage inductance, core nonlinearity or physical grid current.

## 4. Results

| Cartridge | Ratio | Load label | External secondary network | Zcart at 1 kHz (Ω) | Q1 grid at 1× (mV RMS) | Q1 max Vgk at 5× (V) | Q2 max Vgk at 5× (V) | Q2 H2–H10 THD at 5× |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| DL-103* | 1:16 | 40 Ω | 12.1 kΩ ∥ 47 kΩ | 39.650 − j0.181 | 2.2436 | −2.4360 | −1.6321 | 0.01412% |
| DL-103 | 1:16 | 100 Ω | 59 kΩ ∥ 47 kΩ | 101.987 − j1.296 | 3.3660 | −2.4306 | −1.6249 | 0.02119% |
| DL-103 | 1:16 | 500 Ω | 147 kΩ; 47 kΩ removed | 500.915 − j32.616 | 4.4249 | −2.4255 | −1.6181 | 0.02786% |
| DL-103* | 1:32 | 40 Ω | 402 kΩ ∥ 47 kΩ | 40.023 − j0.813 | 4.7295 | −2.4240 | −1.6161 | 0.02978% |
| DL-103 | 1:32 | 100 Ω | 116 kΩ; 47 kΩ removed | 101.827 − j5.371 | 6.8561 | −2.4137 | −1.6024 | 0.04316% |
| DL-103 | 1:32 | 500 Ω | 1.24 MΩ; 47 kΩ removed | 501.226 − j141.481 | 8.9274 | −2.4037 | −1.5892 | 0.05620% |
| Quintet Red | 1:16 | 40 Ω | 12.1 kΩ ∥ 47 kΩ | 39.650 − j0.181 | 6.3844 | −2.4160 | −1.6055 | 0.04019% |
| Quintet Red | 1:16 | 100 Ω | 59 kΩ ∥ 47 kΩ | 101.987 − j1.296 | 7.3085 | −2.4115 | −1.5995 | 0.04601% |
| Quintet Red | 1:16 | 500 Ω | 147 kΩ; 47 kΩ removed | 500.915 − j32.616 | 7.8521 | −2.4089 | −1.5961 | 0.04943% |
| Quintet Red | 1:32 | 40 Ω | 402 kΩ ∥ 47 kΩ | 40.023 − j0.813 | 13.4130 | −2.3820 | −1.5605 | 0.08444% |
| Quintet Red | 1:32 | 100 Ω | 116 kΩ; 47 kΩ removed | 101.827 − j5.371 | 14.8845 | −2.3749 | −1.5511 | 0.09371% |
| Quintet Red | 1:32 | 500 Ω | 1.24 MΩ; 47 kΩ removed | 501.226 − j141.481 | 15.7777 | −2.3706 | −1.5454 | 0.09933% |

*The 40 Ω DL-103 rows violate the manufacturer's ≥100 Ω recommended load and are sensitivity data only.

## 5. Cross-checks

- The complete-interface reflected loads agree with the separate load-reconciliation calculation to the displayed precision.
- The 12 SUT-to-grid signal values were independently recalculated by direct complex-impedance reduction (Thevenin divider through the secondary load and coupling/grid branch); the independent divider and two-node nodal solution agree within 6.94×10⁻¹⁸ V absolute.
- The Q1/Q2 phase solver was repeated at 4096 and 8192 phases. Across the ten non-duplicated cartridge/load combinations, the displayed Q2 H2–H10 THD changes by less than 1.5×10⁻¹³ percentage points (floating-point summation noise); Vgk results agree to displayed precision.
- The calculation uses the existing Q1/Q2 Koren equations and phase-resolved cathode tracking, rather than adding the full Q2 grid waveform to a fixed cathode voltage.

These are analytical/numerical cross-checks, not SPICE or hardware validation.

## 6. Engineering interpretation

1. No listed case reaches the approximate Vgk=0 marker in Q1 or Q2 at the 5×, 1 kHz stress point. This is not a full-chain overload pass.
2. Increasing the secondary load from 40 Ω to 500 Ω increases the Q1 grid signal and Q2 drive. The 1:32 ratio produces materially higher drive than 1:16.
3. For DL-103, only ≥100 Ω cases may be considered for normal operation. Even then, 1:32 remains conditional on its unsubstantiated low-frequency loaded response and transformer measurements.
4. Quintet Red 1:32 reaches approximately 15.78 mV RMS at Q1 for the 500 Ω setting at the 1× cartridge reference, or 78.9 mV RMS at 5×. This warrants downstream Q3/Q4 and line-stage overload analysis at the same exact load before any ratio/load recommendation.
5. The 1:32 / 500 Ω secondary load has a substantial capacitive component in the cartridge-referred impedance (−j141.5 Ω at 1 kHz); do not describe it as a purely resistive 500 Ω load.

## 7. Limitations and required follow-on

- The 5× stress multiplier is an assumption, not an approved maximum groove-velocity specification.
- The model is quasi-static at 1 kHz. It omits grid current/conduction and clipping recovery, and uses a third-party Koren E88CC model with a material mismatch against JJ typical operating-point data.
- The 1 kHz calculation does not include the RIAA boost at low frequency, cartridge velocity/frequency envelope, transformer core flux/nonlinearity, Lm, leakage inductance, distributed capacitance or frequency-dependent winding loss.
- Q3/Q4 and the line stage are not included in this report. Their existing 1 kHz full-chain report uses fixed-47-kΩ SUT signals and must not be extrapolated to these E96 loads without recalculation.
- No SPICE simulation, transformer measurement, physical overload test or safety review was performed.

**Disposition:** analytical partial result only. No transformer ratio, MC load, circuit value or G2 gate closure is approved.


## 8. Correction — actual 49.3 kΩ connector resistor (2026-12-02)

**Supersession:** The Section 2/4 low-load E96 networks used 47 kΩ as the external MM termination. The actual input network uses 49.3 kΩ; the 1 MΩ grid-return branch through 2.2 µF brings the effective MM termination to approximately 47 kΩ at 1 kHz. The Q1/Q2 load-network constants are corrected in analysis/phono/e88cc_mm_selectable_load_headroom.py. Rows whose load networks changed are recalculated below; the other 1:16/500 Ω, 1:32/100 Ω and 1:32/500 Ω rows are unchanged.

Corrected affected rows at 5×, 1 kHz:

| Cartridge | Ratio | Load label | External secondary network | Zcart at 1 kHz (Ω) | Q1 grid at 1× (mV RMS) | Q1 max Vgk at 5× (V) | Q2 max Vgk at 5× (V) | Q2 min Vgk at 5× (V) | Q2 output (V RMS) | Q2 H2–H10 THD |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| DL-103* | 1:16 | 40 Ω | 12.1 kΩ ∥ 49.3 kΩ | 40.005 − j0.185 | 2.2549 | −2.4360 | −1.6320 | −1.6611 | 0.2050 | 0.01420% |
| DL-103 | 1:16 | 100 Ω | 59 kΩ ∥ 49.3 kΩ | 104.571 − j1.364 | 3.3917 | −2.4305 | −1.6247 | −1.6684 | 0.3084 | 0.02135% |
| DL-103* | 1:32 | 40 Ω | 287 kΩ ∥ 49.3 kΩ | 40.016 − j0.812 | 4.7291 | −2.4240 | −1.6161 | −1.6770 | 0.4300 | 0.02977% |
| Quintet Red | 1:16 | 40 Ω | 12.1 kΩ ∥ 49.3 kΩ | 40.005 − j0.185 | 6.3967 | −2.4159 | −1.6054 | −1.6878 | 0.5816 | 0.04027% |
| Quintet Red | 1:16 | 100 Ω | 59 kΩ ∥ 49.3 kΩ | 104.571 − j1.364 | 7.3245 | −2.4115 | −1.5994 | −1.6938 | 0.6659 | 0.04611% |
| Quintet Red | 1:32 | 40 Ω | 287 kΩ ∥ 49.3 kΩ | 40.016 − j0.812 | 13.4126 | −2.3820 | −1.5605 | −1.7333 | 1.2194 | 0.08444% |

*The 40 Ω DL-103 rows remain characterization only and are below its manufacturer-recommended minimum load.

The six affected rows were recalculated with the same phase-resolved Koren Q1/Q2 model at 8192 phases. A 4096-phase repeat changed Q2 H2–H10 THD by less than 8.6×10⁻¹⁴ percentage points for these cases. This is numerical convergence, not SPICE or physical validation.

The corrected 1:16 / 100 Ω network yields 104.571 Ω real at 1 kHz, providing 4.571 Ω nominal margin over the DL-103's 100 Ω minimum. The 1:16 / 100 Ω phono input signal increases slightly relative to the superseded network; downstream overload records must use the corrected phono source levels. The 1:32 / 40 Ω resistor changes from 402 kΩ to 287 kΩ while preserving approximately 40 Ω cartridge-referred loading.

No grid-current model, physical overload test, transformer measurement, SPICE simulation or G2 gate closure is claimed.
