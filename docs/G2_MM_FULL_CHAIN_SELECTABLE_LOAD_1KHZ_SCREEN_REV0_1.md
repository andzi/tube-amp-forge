# G2 — Corrected E96-Load Full-Chain 1 kHz Overload Screen

**Revision:** 0.1  
**Recorded:** 2026-12-02  
**Status:** Analytical four-triode quasi-static screen; proposal only  
**Gate:** G2 PHONO MM/MC — OPEN  
**Calculation:** `analysis/phono/mm_full_chain_selectable_load_1khz.py`

## 1. Objective

Extend the corrected selectable-load Q1/Q2 screen through the passive N1 RIAA network and the ECC83S post-RIAA gain/final-follower stages. The purpose is to identify how the corrected E96 load arrangements affect full-chain 1 kHz output level, distortion and tube operating trajectories at the existing 5× cartridge-output stress assumption.

This report supersedes extrapolation of the fixed-47-kΩ full-chain results to selectable-load cases. It does not replace full-band overload, grid-current or physical verification.

## 2. Inputs and method

- Same cartridge source proxies, LL1941 winding DCR, complete MM interface and corrected E96 networks as in `docs/G2_LL1941_E96_SELECTABLE_LOAD_Q1_Q2_HEADROOM_REV0_1.md`.
- DL-103 cases are retained only at 100 Ω and 500 Ω; its 40 Ω settings are excluded because they violate its ≥100 Ω recommended load.
- Quintet Red cases include 40 Ω, 100 Ω and 500 Ω.
- SUT-to-Q1 grid voltage is solved with the full secondary complex network at 1 kHz.
- The 5× multiplier is applied to the Q1 grid input.
- Four-triode nonlinear quasi-static Koren solver: E88CC Q1/Q2, ECC83S Q3/Q4, with the passive N1 RIAA harmonic transfer between Q2 and Q3.
- Q4 uses the existing 100 kΩ AC-coupled output load.
- 8192 phase samples per cycle. The 4096/8192 convergence comparison was independently run for all ten cases.

The Koren models are third-party fits; the E88CC model mismatch against JJ typical data is material. No grid-current law is present.

## 3. Results at 5×, 1 kHz

| Cartridge | Ratio | Load | Q1 grid at 1× (mV RMS) | Q3 max Vgk (V) | Q4 Vgk range (V) | Q4 max current (mA) | Q4 max Pd (W) | Q4 max Rk power (W) | Phono output (V RMS) | H2–H10 THD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DL-103 | 1:16 | 100 Ω | 3.3660 | −1.0066 | −0.8427 to −0.6879 | 2.1066 | 0.3506 | 0.1737 | 1.9801 | 0.08574% |
| DL-103 | 1:16 | 500 Ω | 4.4249 | −0.9931 | −0.8675 to −0.6639 | 2.1371 | 0.3538 | 0.1774 | 2.6029 | 0.11274% |
| DL-103 | 1:32 | 100 Ω | 6.8561 | −0.9622 | −0.9247 to −0.6092 | 2.2072 | 0.3610 | 0.1859 | 4.0326 | 0.17480% |
| DL-103 | 1:32 | 500 Ω | 8.9274 | −0.9358 | −0.9740 to −0.5630 | 2.2668 | 0.3669 | 0.1933 | 5.2503 | 0.22780% |
| Quintet Red | 1:16 | 40 Ω | 6.3844 | −0.9682 | −0.9136 to −0.6198 | 2.1936 | 0.3596 | 0.1842 | 3.7553 | 0.16275% |
| Quintet Red | 1:16 | 100 Ω | 7.3085 | −0.9564 | −0.9354 to −0.5991 | 2.2202 | 0.3623 | 0.1875 | 4.2986 | 0.18636% |
| Quintet Red | 1:16 | 500 Ω | 7.8521 | −0.9495 | −0.9483 to −0.5869 | 2.2359 | 0.3638 | 0.1894 | 4.6182 | 0.20027% |
| Quintet Red | 1:32 | 40 Ω | 13.4130 | −0.8787 | −1.0822 to −0.4642 | 2.3951 | 0.3788 | 0.2098 | 7.8856 | 0.34314% |
| Quintet Red | 1:32 | 100 Ω | 14.8845 | −0.8600 | −1.1182 to −0.4322 | 2.4370 | 0.3825 | 0.2153 | 8.7495 | 0.38119% |
| Quintet Red | 1:32 | 500 Ω | 15.7777 | −0.8486 | −1.1402 to −0.4128 | 2.4624 | 0.3847 | 0.2187 | 9.2737 | 0.40435% |

The 40 Ω Quintet Red settings exceed the manufacturer's >20 Ω minimum. The DL-103 cases shown are all at or above its ≥100 Ω recommendation by the calculated 1 kHz real impedance; winding/contact/layout and tolerance effects remain outside this analysis.

## 4. Findings

1. **Q4 is closer to the approximate Vgk=0 marker than Q3 in all ten evaluated cases.** For the most demanding listed case (Quintet Red, 1:32, 500 Ω), Q4 reaches −0.4128 V while Q3 reaches −0.8486 V. The prior broad statement that Q3 is always the closest stage must not be applied to this ECC83S-Q4 configuration.
2. None of the ten cases crosses the approximate Vgk=0 marker in this 1 kHz Koren calculation. This does not establish a safe overload limit: grid conduction is not modeled.
3. The 1:32 Quintet Red cases produce 7.89–9.27 V RMS at the phono output under the 5× assumption, with 0.343–0.404% modeled H2–H10 THD. This is a material downstream line-stage/headroom and system-distortion concern, even though the model does not predict positive-grid crossing.
4. The 1:16 Quintet Red cases produce 3.76–4.62 V RMS at 5×, with 0.163–0.200% modeled H2–H10 THD. These levels also require downstream gain/volume-position analysis.
5. The 1:32 ratio remains an unsubstantiated alternative because the LL1941 manufacturer low-frequency condition is published only for 1:16; no loaded transformer measurement is available.

## 5. Numerical cross-check

- The full-chain calculation was repeated at 4096 and 8192 phase samples for all ten cases.
- Across those repeats, output RMS and displayed H2–H10 THD agree to floating-point summation precision; maximum absolute THD difference is below 7×10⁻¹⁴ percentage points.
- Q3/Q4 peak Vgk differences are below 1.3×10⁻⁸ V.
- The SUT-to-grid input signal is independently cross-checked against direct complex-impedance reduction in the preceding Q1/Q2 report.

This is numerical convergence and independent analytical cross-checking, not SPICE validation.

## 6. Limitations and required work

- Single-frequency 1 kHz, quasi-static model; no full-band RIAA overload, warp/subsonic, high-frequency groove velocity or intermodulation analysis.
- No physical grid-current/conduction model, clipping recovery or transient storage effects.
- No LL1941 Lm, leakage inductance, distributed capacitance, core loss, core flux or level-dependent saturation model.
- No cartridge complex impedance, source-inductance or cable-parasitic model.
- Third-party Koren tube models; E88CC typical-point mismatch is material; no tube-to-tube, section-mismatch, ageing or thermal tolerance distribution.
- Q4 output load is 100 kΩ. The actual volume-control/source-selector load and its setting-dependent transfer/noise must be integrated before treating these output levels as final.
- No LTspice/SPICE run, transformer measurement, physical overload test or qualified safety review.

**Disposition:** this is a conditional analytical full-chain screen only. It does not approve any ratio, load, circuit value or G2 gate closure.


## 7. Correction — actual 49.3 kΩ connector resistor (2026-12-02)

**Supersession:** The load networks in Sections 2–3 used 47 kΩ as the external MM termination. The actual input uses a 49.3 kΩ resistor with the 1 MΩ grid-return branch through 2.2 µF, giving approximately 47 kΩ effective termination at 1 kHz. The full-chain input-load constants are corrected in analysis/phono/mm_full_chain_selectable_load_1khz.py.

The changed load networks are recalculated below. Other 1:16/500 Ω, 1:32/100 Ω and 1:32/500 Ω rows are unchanged.

| Cartridge | Ratio | Load | Q1 grid at 1× (mV RMS) | Q3 max Vgk (V) | Q4 Vgk range (V) | Q4 max current (mA) | Q4 max Pd (W) | Q4 max Rk power (W) | Phono output (V RMS) | H2–H10 THD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DL-103 | 1:16 | 100 Ω | 3.3917 | −1.0063 | −0.8433 to −0.6873 | 2.1073 | 0.3507 | 0.1738 | 1.9951 | 0.08639% |
| Quintet Red | 1:16 | 40 Ω | 6.3967 | −0.9680 | −0.9138 to −0.6195 | 2.1940 | 0.3597 | 0.1843 | 3.7624 | 0.16306% |
| Quintet Red | 1:16 | 100 Ω | 7.3245 | −0.9562 | −0.9358 to −0.5987 | 2.2207 | 0.3623 | 0.1876 | 4.3080 | 0.18677% |
| Quintet Red | 1:32 | 40 Ω | 13.4126 | −0.8787 | −1.0822 to −0.4642 | 2.3951 | 0.3788 | 0.2098 | 7.8854 | 0.34313% |

The affected cases were recalculated with the same four-triode Koren quasi-static model at 4096 and 8192 phase samples. Output RMS agrees to numerical precision and the largest THD change is below 8.6×10⁻¹⁴ percentage points. The 1:16/100 Ω DL-103 phono output changes from 1.9801 V RMS to 1.9951 V RMS at the 5× stress assumption; the 1:16 Quintet Red 100 Ω output changes from 4.2986 V RMS to 4.3080 V RMS.

The correction does not change the qualitative conclusion: the 1:32 Quintet Red cases remain high-drive cases requiring a separate downstream feasibility assessment; all full-chain results remain 1 kHz analytical stress screens, not validated overload limits. No SPICE simulation, transformer measurement, physical overload test or G2 gate closure is claimed.
