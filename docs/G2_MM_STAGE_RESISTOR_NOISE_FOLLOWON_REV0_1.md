# G2 — MM Phono Stage Resistor Thermal-Noise Follow-On

**Revision:** 0.1  
**Recorded:** 2026-11-30T23:14:54+02:00 (Europe/Vilnius)  
**Status:** Analytical resistor-noise calculation; partial budget updated  
**Gate:** G2 PHONO MM/MC — OPEN

## 1. Reason for this follow-on

The earlier integrated MM partial-noise report combined cartridge/input resistors, N1 RIAA resistors and Blencowe empirical tube noise, but omitted the thermal noise of the stage plate/cathode resistors and the 100 kΩ output analysis load. That omission understated the modeled subtotal. This follow-on adds those terms and supersedes the earlier subtotal as the current included-source estimate.

## 2. Included stage resistors

The candidate circuit and small-signal operating points are unchanged:

- Q1 E88CC input gain: 100 kΩ plate resistor; 1.5 kΩ unbypassed cathode resistor.
- Q2 E88CC RIAA follower: 6.8 kΩ cathode resistor.
- Q3 ECC83S post-RIAA gain: 180 kΩ plate resistor; 1.5 kΩ cathode resistor bypassed by 470 µF.
- Q4 ECC83S final follower: 40.2 kΩ cathode resistor.
- Phono output analysis load: 100 kΩ.

All resistors are assumed to be at 293.15 K. The tube gm/rp values and stage transfer functions come from the existing Koren-based candidate model. Resistor noise is represented by Norton current-noise PSD \(4kT/R\) and propagated through the complex small-signal stage network.

## 3. Calculation results

All terms are output-referred and integrated over 200 Hz–20 kHz using 100,001 logarithmically spaced points.

| Resistor noise source | Output contribution |
|---|---:|
| Q1 100 kΩ plate resistor | 5.2427 µV RMS |
| Q1 1.5 kΩ unbypassed cathode resistor | 37.3069 µV RMS |
| Q2 6.8 kΩ cathode resistor | 0.0532 µV RMS |
| Q3 180 kΩ plate resistor | 1.9452 µV RMS |
| Q3 1.5 kΩ cathode resistor, 470 µF bypassed | 0.0052 µV RMS |
| Q4 40.2 kΩ cathode resistor | 0.0435 µV RMS |
| 100 kΩ phono output load | 0.0276 µV RMS |
| **RSS** | **37.7237 µV RMS** |

The Q1 unbypassed cathode resistor dominates this group. The Q3 cathode resistor is strongly shunted by its 470 µF bypass capacitor over the stated band. The 100 kΩ output load contributes very little because it is driven by the low-impedance final follower.

## 4. Revised MM partial noise subtotal

Adding this group in RSS to the previous tube, cartridge/input-network and N1 RIAA resistor terms gives:

| Total MM cartridge capacitance | Previous subtotal | Added stage-resistor RSS | Revised partial included-source RSS |
|---:|---:|---:|---:|
| 150 pF | 108.5017 µV | 37.7237 µV | 114.8725 µV RMS |
| 200 pF | 109.5518 µV | 37.7237 µV | 115.8649 µV RMS |
| 250 pF | 110.1841 µV | 37.7237 µV | 116.4629 µV RMS |
| 300 pF | 110.5386 µV | 37.7237 µV | 116.7984 µV RMS |

The former 108.50–110.54 µV RMS subtotal is superseded. The revised 114.87–116.80 µV RMS values are still **partial**, not complete noise-floor or S/N results.

## 5. Revised LL1941 SUT-fed MC partial noise subtotal

The same stage-resistor RSS is added to the three LL1941 SUT cases:

| Case | Previous partial RSS | Revised partial RSS | 1 kHz phono signal | Revised partial signal/noise ratio |
|---|---:|---:|---:|---:|
| DL-103, 1:16 | 116.8275 µV | 122.7671 µV RMS | 0.4547 V RMS | 71.37 dB |
| Quintet Red, 1:16 | 89.6458 µV | 97.2597 µV RMS | 0.8933 V RMS | 79.26 dB |
| Quintet Red, 1:32 | 108.7052 µV | 115.0648 µV RMS | 1.6042 V RMS | 82.89 dB |

These ratios remain only comparisons of a 1 kHz reference signal against a partial, unweighted 200 Hz–20 kHz modeled-noise subtotal. They are not final phono S/N predictions or compliance results.

## 6. Cross-check and limitations

- The common-cathode plate/cathode resistor transfers were checked against direct solution of the two-node small-signal admittance equations.
- The final follower cathode-resistor and output-load transfers were checked against direct solution of the two-node output network.
- The resistor Norton PSDs have units A²/Hz; transfer magnitudes squared convert them to output V²/Hz; integration gives V².

The result still excludes:
- 80 V follower grid-bias reference supply noise and its divider/reference resistors.
- Grid-stopper resistors where values and placement are not frozen.
- Capacitor ESR/leakage/dielectric noise and resistor excess noise.
- B+ ripple, rectifier charging-current coupling, heater hum, ground return coupling, magnetic/electric pickup and microphonics.
- Tube-to-tube noise variation and the uncertainty in Koren-derived gm/rp.
- Noise outside 200 Hz–20 kHz and any final measurement weighting.

The analysis uses idealized small-signal active-stage models. It is not a SPICE noise simulation or physical measurement.

## 7. Engineering disposition

**Classification:** analytical calculation / assumptions / model-dependent estimate.  
**Status:** proposal only; no circuit value or noise requirement approved.

The unbypassed Q1 cathode resistor is a significant modeled noise source. This does not justify changing its value or adding a bypass capacitor: either change affects gain, feedback, distortion, operating point and input loading and requires a separate design calculation and approval.

## 8. Updated reproducible calculations

- analysis/phono/mm_stage_resistor_noise.py — individual plate/cathode/output-load resistor contributions.
- analysis/phono/mm_integrated_partial_noise_budget.py — updated MM integrated partial noise subtotal.
- analysis/phono/sut_integrated_partial_noise.py — updated LL1941 SUT-fed MC integrated partial noise subtotal.

The two integrated scripts now import the common stage-resistor calculation. Their exact committed versions have been read back, but a clean-checkout execution has not yet been performed.

No SPICE simulation, physical noise measurement, tube characterization, qualified safety review or G2 gate closure is claimed.


## Proposed 50 kΩ T-pad input-load sensitivity — 2026-12-01

The original calculation above uses a 100 kΩ output-load resistor. Repeating the same 200 Hz–20 kHz Norton-noise propagation with a 50 kΩ resistive termination gives:

| Resistor noise source | Output contribution |
|---|---:|
| Q1 100 kΩ plate resistor | 5.2173 µV RMS |
| Q1 1.5 kΩ unbypassed cathode resistor | 37.1262 µV RMS |
| Q2 6.8 kΩ cathode resistor | 0.0529 µV RMS |
| Q3 180 kΩ plate resistor | 1.9358 µV RMS |
| Q3 1.5 kΩ cathode resistor, 470 µF bypassed | 0.0051 µV RMS |
| Q4 40.2 kΩ cathode resistor | 0.0433 µV RMS |
| 50 kΩ output termination resistor | 0.0388 µV RMS |
| **RSS** | **37.5410 µV RMS** |

The 50 kΩ termination changes the modeled stage-resistor RSS by only −0.183 µV relative to the 100 kΩ case. The actual proposed T-pad ladder is not a single resistor; its resistor-network noise versus attenuation setting is not included. This is a first-order matched-load approximation, not the final volume-control noise model.

The calculation function and script now accept an explicit output-load argument and the command-line run prints both 100 kΩ and 50 kΩ cases. The script was inspected after editing but has not been executed as a file in this runtime.
