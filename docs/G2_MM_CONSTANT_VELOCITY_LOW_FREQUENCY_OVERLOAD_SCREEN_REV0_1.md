# G2 — Conditional Constant-Velocity Low-Frequency Overload Screen

**Revision:** 0.1  
**Recorded:** 2026-12-01  
**Status:** Conditional analytical stress screen; not an approved overload requirement  
**Gate:** G2 PHONO MM/MC — OPEN

## 1. Objective

Determine whether the 1 kHz 5× cartridge-output screen is sufficient to characterize phono-stage overload. It is not: the approved three-time-constant RIAA playback response increases gain strongly at low frequencies. This calculation extends the same 5× input amplitudes across frequency under an explicit constant-cartridge-voltage / constant-groove-velocity idealization and finds the approximate frequencies where Q3 or the ECC83S Q4 reaches (V_{gk}=0).

This is a conditional stress calculation only. It does not assert that a real record contains 25 cm/s groove velocity at every frequency.

## 2. Inputs and assumptions

- Existing MM/RIAA chain: E88CC Q1 gain, E88CC Q2 RIAA follower, passive N1 network, ECC83S Q3 gain and ECC83S Q4 cathode follower.
- Q4 output load: 50 kΩ, representing the proposed 50 kΩ matched T-pad input termination. This load is not approved.
- Q4 grid return: 1 MΩ, as in the original ECC83S candidate.
- RIAA response: approved 3180/318/75 µs characteristic; no additional 7950 µs pole or subsonic filter is added.
- The 1 kHz cartridge/SUT voltage is held constant with frequency. For MC, the LL1941 loaded 1 kHz secondary voltage is assumed flat with frequency; transformer core, leakage inductance, winding capacitance and low-frequency response are omitted.
- The 5× signal multiplier is an engineering stress assumption, not an approved groove-velocity requirement.
- Q3 uses the existing small-signal Koren-derived transfer and 470 µF cathode bypass.
- Q4 uses the ECC83S Koren model with instantaneous cathode-node solution, 50 kΩ AC load and cutoff handling. Grid current is not modeled.
- The approximate positive-grid boundary is (V_{gk}=0). Actual grid current may begin progressively and is not represented by the model.

## 3. Signal levels and transfer

The 5× source voltages applied at the Q1 grid are:

| Source case | 5× input at Q1 grid |
|---|---:|
| Ortofon 2M Red MM | 27.500 mV RMS |
| Denon DL-103 / LL1941 1:16 | 19.495 mV RMS |
| Ortofon Quintet Red / LL1941 1:16 | 38.050 mV RMS |
| Ortofon Quintet Red / LL1941 1:32 | 68.630 mV RMS |

The calculated 1 kHz gains from Q1 grid are:
- Q3 grid: 1.80168 V/V.
- Q4 grid: 120.90995 V/V.

The normalized Q4-grid transfer (including Q1, Q2, RIAA, Q3 and the Q3-to-Q4 coupling capacitor) is:

| Frequency | Relative Q4-grid gain |
|---:|---:|
| 20 Hz | +19.31 dB (9.232×) |
| 50 Hz | +16.97 dB (7.057×) |
| 100 Hz | +13.11 dB (4.524×) |
| 200 Hz | +8.24 dB (2.581×) |
| 250 Hz | +6.69 dB (2.161×) |
| 1 kHz | 0 dB (1×) |

The ECC83S Q4 nonlinear phase solution at 50 kΩ gives a Q4-grid input boundary of approximately **17.950 V RMS** for the maximum instantaneous Vgk to reach zero.

## 4. Conditional Vgk=0 crossing frequencies

At 20 Hz, the stage-by-stage screening values are:

| Source case | Q1 maximum Vgk | Q2 maximum Vgk | Q3 maximum Vgk | Q4 boundary |
|---|---:|---:|---:|---|
| 2M Red MM, 5× | −2.420 V | −1.615 V | −0.402 V | Crossed |
| DL-103 / LL1941 1:16, 5× | −2.428 V | −1.624 V | −0.590 V | Crossed |
| Quintet Red / LL1941 1:16, 5× | −2.410 V | −1.604 V | −0.154 V | Crossed |
| Quintet Red / LL1941 1:32, 5× | −2.380 V | −1.569 V | +0.566 V | Crossed |

Q1 values are phase-resolved Koren estimates. Q2 values are first-order loaded cathode-follower estimates. Q3 values include the frequency-dependent cathode-bypass response. Q4 is evaluated with the nonlinear instantaneous cathode solution. Positive Q3/Q4 values indicate the approximate boundary has been crossed; the model has no grid-current law and values beyond crossing are not physical predictions.

Using the constant-voltage-with-frequency assumption, the calculated crossing frequencies are:

| Source case | Q4 (V_{gk}=0) crossing | Q3 (V_{gk}=0) crossing | First predicted stage |
|---|---:|---:|---|
| 2M Red MM, 5× | 78.47 Hz | Below 20 Hz | Q4 |
| DL-103 / LL1941 1:16, 5× | 42.23 Hz | Below 20 Hz | Q4 |
| Quintet Red / LL1941 1:16, 5× | 120.75 Hz | Below 20 Hz | Q4 |
| Quintet Red / LL1941 1:32, 5× | 249.62 Hz | 66.80 Hz | Q3 |

For Q3, the calculation uses the frequency-dependent cathode-bypass impedance and the resulting grid-to-cathode small-signal transfer. For Q4, the crossing is found from the nonlinear instantaneous cathode solution, not by adding the full grid voltage to quiescent Vgk. The Q4 crossing listed for Quintet Red / LL1941 1:32 is a linear-chain extrapolation only: Q3 has already crossed its own Vgk=0 boundary at 66.80 Hz, so the downstream Q4 input predicted at 249.62 Hz is not a physically valid first-overload prediction.

At 20 Hz, the linear Q3 calculation predicts maximum Vgk of approximately −0.402 V (2M Red), −0.590 V (DL-103 1:16), −0.154 V (Quintet 1:16) and +0.566 V (Quintet 1:32). The positive 1:32 value indicates that Q3 has crossed the approximate boundary. Q4 also crosses for all four cases under this idealized constant-velocity extrapolation. Values predicted after crossing are not physically reliable because grid current is absent from the model.

## 5. Engineering interpretation

1. A 1 kHz 5× headroom result does not establish full-band overload capability. The three-time-constant RIAA characteristic raises the low-frequency signal substantially.
2. Under the deliberately severe constant-velocity extrapolation, Q4 is the first predicted positive-grid stage for 2M Red, DL-103 1:16 and Quintet 1:16. For Quintet 1:32, Q3 reaches the boundary first.
3. These results must not be interpreted as proof that actual records overload the stage at these frequencies. Low-frequency groove displacement, record-cutting limits, cartridge mechanics, warp content, playback-system rumble and transformer response determine the real input envelope. The present project requirements do not define maximum groove velocity versus frequency.
4. The 1:32 option cannot be approved or rejected from the 1 kHz-only screen. It has higher output and reaches the conditional Q3 boundary at a higher frequency than the 1:16 option under this assumed envelope.
5. Adding a subsonic high-pass or changing the approved RIAA characteristic is not authorized by this calculation. Any such change would require a separately defined proposal and approval against PH-001.

## 6. Limitations

- Constant cartridge voltage with frequency is an idealization of constant groove velocity, not a measured record envelope.
- The LL1941 loaded secondary is treated as flat; transformer low-frequency response and core saturation are omitted.
- The MM cartridge source R-L and input loading frequency response are not applied to the source voltage envelope in this calculation.
- E88CC Koren-model mismatch against JJ typical data remains material.
- ECC83S and ECC83S Q4 model parameters are third-party Koren fits; the model has no grid-current law.
- Q3 is screened with small-signal transfer up to the boundary; nonlinear compression and plate swing are not included in this frequency-dependent calculation.
- No LTspice simulation, full nonlinear multi-frequency transient simulation, physical measurement or prototype test was performed.
- No maximum groove-velocity envelope or overload acceptance criterion is approved.

## 7. Required next engineering work

1. Define a defensible input-voltage / groove-velocity envelope versus frequency from the intended cartridge population and record/playback use case. Do not infer it from the 5× 1 kHz stress assumption.
2. Obtain and model the LL1941 frequency response and cartridge source impedances before applying the MC results.
3. Run a coupled nonlinear time-domain model with grid current, the exact RIAA network, Q3 cathode bypass, Q4 output load and the chosen source envelope.
4. Recheck Q1/Q2 nonlinear behavior and tube spread once the envelope is defined.
5. Compare the resulting overload envelope with PH-001 and the approved MM/MC requirements; keep any additional subsonic filter as a separate proposal.

No circuit, tube, SUT ratio, RIAA modification or overload limit is approved by this screen.

## 8. Calculation provenance

- Small-signal transfer equations: analysis/phono/mm_full_chain_ac_response.py.
- Q1–Q4 Koren model and operating points: analysis/phono/mm_full_chain_1khz_screen.py.
- Conditional frequency sweep and nonlinear Q4 boundary calculation: analysis/phono/mm_constant_velocity_low_frequency_screen.py.
- JJ ECC83S limiting values: manufacturer datasheet, https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc83s.pdf.

**Evidence classification:** calculated small-signal transfer; quasi-static Koren-model Q4 boundary; assumed constant-velocity input envelope; engineering interpretation. No simulation or measurement is claimed.


## LL1941 response limitation — 2026-12-01

The flat-SUT assumption used for the MC cases is not a loaded-response prediction. The LL1941 datasheet specifies 10 Hz–100 kHz ±1 dB only for serial 1:16 with a 10 Ω source and open secondaries; it gives no corresponding 1:32 response condition. The first-order magnetizing-inductance sensitivity in docs/G2_LL1941_LOADED_MC_SUT_SCREEN_REV0_2.md Section 17 shows that a 40 Ω DL-103 source can have materially more low-frequency attenuation than the datasheet test condition under some plausible Lm scenarios. Such attenuation would reduce the MC signal and improve overload margin, but would also alter the phono response. Therefore the MC crossing frequencies in this report are conditional flat-transformer upper-signal estimates only; loaded LL1941 response must be measured or modelled from validated parameters before an overload limit is stated.
