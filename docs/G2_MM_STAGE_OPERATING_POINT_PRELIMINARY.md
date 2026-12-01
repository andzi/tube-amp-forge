# G2 MM Phono — Preliminary Input, RIAA and Output Stage Operating Point

**Revision:** 0.5  
**Updated:** 2026-11-30T22:29:22+02:00 (Europe/Vilnius)  
**Status:** Proposed operating-point set for simulation; not approved or frozen  
**Gate:** G2 phono  
**Date:** 2026-11-30T00:09:13+02:00 (initial Git commit)

## 1. Objective and requirements

Integrate the MM input loading, low-impedance RIAA network, gain allocation and tube operating points into one internally consistent candidate.

Relevant requirements: PH-001 (RIAA), PH-002 (MM loading), PH-005 (filtered phono supply), IN-002 (MM input), SYS-002 (tube-based main audio path), PERF-011/012 (line gain and 2 V RMS S/N reference).

## 2. Confirmed inputs and assumptions

- MM input: 47 kΩ // proposed 100 pF at the preamplifier input connector. The total cartridge capacitance also includes tonearm wiring and interconnect cable; for the Ortofon 2M Red example, approximately 50–200 pF external cable/arm capacitance would bring the total into its 150–300 pF recommendation.
- Representative cartridge: Ortofon 2M Red, 5.5 mV RMS at 1 kHz and 5 cm/s.
- Provisional net line-stage gain: +10 dB, measured at the output connector with tone flat and volume maximum.
- Required phono gain for 2.00 V system output: approximately 41.2 dB at 1 kHz.
- Buffered N1 passive RIAA network: R1 10.2 kΩ, R2 806 Ω, C1 293 nF, C2 100 nF, 22 µF input coupling, 2.2 µF output coupling.
- The RIAA network is driven by an E88CC cathode follower with approximately 90 Ω source impedance and loaded by the post-RIAA ECC83S grid. The linear network model uses 170 pF for that grid input, representing a first-order Miller/interelectrode capacitance estimate.
- The 80 V follower grid-bias reference is a proposal and is separate from the heater elevation. A 40 V phono heater-elevation candidate is carried after the 80 V heater-elevation proposal was found to exceed the E88CC input triode's negative heater-cathode limit. Startup/shutdown and single-fault checks remain open.

## 3. Why the first-stage tube changes from ECC83S to E88CC

A high-gain ECC83S common-cathode input stage is not a good fit for a 100 pF **total** MM load. At approximately 35.1 dB voltage gain (about 56.9 V/V), its 2.4 pF grid-plate capacitance is Miller-multiplied:

[
C_{in}approx C_{gk}+C_{gp}(1+|A_v|)
=2.3+2.4(1+56.9)approx 141\,pF
]

That already exceeds the proposed 100 pF total before cable and wiring capacitance are added.

The preferred candidate therefore uses an E88CC common-cathode input triode at approximately 25.6 dB gain. Using the source Koren model's 3.7 pF grid-cathode and 2.3 pF grid-plate capacitances:

[
C_{in}approx3.7+2.3(1+19.1)approx49.9\,pF
]

This leaves approximately 50 pF for socket, internal wiring and connector capacitance if the preamplifier itself is to remain at or below 100 pF. External tonearm/cable capacitance is additional and must be specified for the cartridge. This is a first-order estimate, not a guarantee; actual tube capacitance and wiring must be measured. A cascode input stage remains an alternative if more internal input-capacitance margin is needed.

## 4. Proposed signal path

Per channel:

1. MM RCA input, nominal 49.3 kΩ shunt load, with cable/wiring capacitance budget.
2. JJ E88CC first triode, common-cathode input gain stage.
3. JJ E88CC second triode, cathode follower driving the passive N1 RIAA network.
4. Full three-time-constant passive N1 RIAA network.
5. JJ ECC83S first triode, post-RIAA common-cathode gain stage.
6. JJ ECC83S second triode, final cathode follower to the line-level source selector.

This uses one E88CC and one ECC83S per channel, the same phono tube count as the prior proposal but with the input and buffer functions reassigned. The low-impedance RIAA drive remains preferred over direct ECC83S plate drive.

## 5. Koren model provenance and point validation

The project now contains a curated subset of the CC0 Koren model library:
- `simulation/models/JJ_Triodes_Koren.lib`
- `simulation/models/LICENSE_CC0.txt`
- `simulation/models/README.md`
- `analysis/models/validate_jj_koren_models.py`

Source library: https://github.com/smalcolmbrown/Koren_Tubes  
The parameters are third-party Koren fits using JJ datasheet information, not JJ-supplied or JJ-endorsed models. The source file blob SHA is recorded in the model README.

Analytical Koren-equation check against JJ published typical points:

| Tube | Parameter | Model | JJ typical | Difference |
|---|---|---:|---:|---:|
| ECC83S | Ia at 250 V, −2 V | 1.261 mA | 1.200 mA | +5.1% |
| ECC83S | gm | 1.660 mA/V | 1.600 mA/V | +3.8% |
| ECC83S | rp | 57.85 kΩ | 62.5 kΩ | −7.4% |
| E88CC | Ia at 90 V, −1.3 V | 13.23 mA | 15.0 mA | −11.8% |
| E88CC | gm | 11.44 mA/V | 12.5 mA/V | −8.5% |
| E88CC | rp | 3.07 kΩ | 2.60 kΩ | +18.1% |
| ECC99 | Ia at 150 V, −4 V | 17.21 mA | 18.0 mA | −4.4% |
| ECC99 | gm | 9.52 mA/V | 9.50 mA/V | +0.2% |
| ECC99 | rp | 2.38 kΩ | 2.30 kΩ | +3.4% |

The E88CC model mismatch is material. Its predictions are suitable for initial topology screening only; verify the model against the actual JJ plate curves before relying on exact operating points or input capacitance.

## 6. Candidate DC operating points

All points below are Koren-model analytical solutions, not measured tube points.

### E88CC input gain triode

| Parameter | Candidate |
|---|---:|
| B+ | 250 V |
| Plate resistor | 100 kΩ |
| Cathode resistor | 1.5 kΩ, unbypassed |
| Ia | 1.631 mA |
| Plate voltage | 86.87 V |
| Cathode voltage | 2.45 V |
| Plate-to-cathode voltage | 84.43 V |
| gm | 4.378 mA/V |
| rp | 6.96 kΩ |
| Plate dissipation | 0.138 W |
| Small-signal gain at 1 kHz | 25.62 dB |
| Output resistance estimate | 35.1 kΩ |
| Miller input capacitance estimate | 49.9 pF |

### E88CC interstage cathode follower

| Parameter | Candidate |
|---|---:|
| Plate rail | 180 V |
| Grid DC reference | 80 V |
| Cathode resistor | 6.8 kΩ |
| Ia | 12.007 mA |
| Cathode voltage | 81.65 V |
| Vgk | −1.65 V |
| Plate-to-cathode voltage | 98.35 V |
| gm | 11.143 mA/V |
| rp | 3.13 kΩ |
| Plate dissipation | 1.181 W |
| Cathode resistor dissipation | 0.980 W |
| Output resistance estimate (unloaded, ideal AC-grounded plate) | 86.14 Ω |

The 1.181 W plate dissipation is below the JJ E88CC 1.5 W per-triode limit by approximately 0.32 W. A 3 W cathode resistor is only a preliminary rating class; thermal derating and startup must be checked.

### ECC83S post-RIAA gain triode

| Parameter | Candidate |
|---|---:|
| B+ | 250 V |
| Plate resistor | 180 kΩ |
| Cathode resistor | 1.5 kΩ |
| Cathode bypass | 470 µF |
| Ia | 0.700 mA |
| Plate voltage | 124.06 V |
| Cathode voltage | 1.049 V |
| Plate-to-cathode voltage | 123.01 V |
| gm | 1.417 mA/V |
| rp | 68.70 kΩ |
| Plate dissipation | 0.0861 W |
| Small-signal gain at 1 kHz | 36.54 dB |

The 470 µF bypass capacitor gives a calculated stage gain variation of less than 0.01 dB from 10 Hz to 50 kHz in the first-order small-signal model. The actual tube model and layout parasitics must be checked in LTspice.

### ECC83S final cathode follower

| Parameter | Candidate |
|---|---:|
| Plate rail | 250 V |
| Grid DC reference | 80 V |
| Cathode resistor | 40.2 kΩ |
| Load | 100 kΩ |
| Ia | 2.009 mA |
| Cathode voltage | 80.76 V |
| Vgk | −0.765 V |
| Plate-to-cathode voltage | 169.24 V |
| gm | 1.999 mA/V |
| rp | 49.0 kΩ |
| Plate dissipation | 0.340 W |
| Cathode resistor dissipation | 0.162 W |
| Output resistance estimate | 500 Ω |
| Gain into 100 kΩ | −0.236 dB |

The former 80 V heater-elevation proposal is invalid: for the E88CC input triode, Vk=2.45 V and Vh=80 V give Vk−Vh=−77.55 V, exceeding JJ's −60 V limit by 17.55 V. The 80 V follower grid references are not heater references and remain separate. Carry +40 V as the revised phono heater-elevation candidate. At the nominal Q-points, Vk−Vh is −37.55 V (E88CC input), +41.65 V (E88CC follower), −38.95 V (ECC83S gain), and +40.76 V (ECC83S final follower). With a center-referenced 6.3 V RMS heater winding, each leg has approximately 4.45 V peak about the reference; the worst corresponding magnitudes are approximately 42.0 V, 46.1 V, 43.4 V and 45.2 V. These static estimates are within the cited limits, but startup/shutdown, loss of reference, heater faults and single-fault conditions remain mandatory.

## 7. Integrated 1 kHz gain budget

The first-order loaded gains are:

| Block | Gain |
|---|---:|
| E88CC input gain stage | +25.62 dB |
| E88CC interstage follower into RIAA input | −0.42 dB |
| Buffered N1 RIAA network, loaded-node-to-grid transfer | −20.080 dB |
| ECC83S post-RIAA gain stage | +36.54 dB |
| ECC83S final follower into 100 kΩ | −0.24 dB |
| **Net MM phono gain** | **+41.41 dB** |

At 5.5 mV RMS cartridge output:
- Calculated phono output: approximately 0.647 V RMS.
- With the provisional +10 dB line-stage gain: approximately **2.05 V RMS** at the system output.

This is close to the 2.00 V RMS S/N reference and demonstrates a coherent gain allocation. It is not a clipping/headroom result.

The standalone RIAA-network study reports −20.152 dB at 1 kHz from a 90 Ω Thevenin source. In the integrated gain budget, the E88CC follower gain already includes loading by the RIAA input impedance; therefore the transfer from the actual loaded follower-output node to the ECC83S grid is −20.080 dB. Using −20.152 dB after the already-loaded follower gain counted the approximately 90 Ω source impedance twice. The standalone 5,000-trial network study remains a valid source-referenced analysis; see `docs/G2_MM_INTERSTAGE_BUFFER_COMPARISON.md`.

## 8. Preliminary phono B+ and heater load

Per stereo pair:
- E88CC input triodes: approximately 3.29 mA.
- E88CC interstage followers: approximately 24.01 mA.
- ECC83S post-RIAA gain triodes: approximately 1.40 mA.
- ECC83S final followers: approximately 4.02 mA.
- **Total phono B+ current: approximately 32.69 mA stereo.**

The two E88CC and two ECC83S heaters draw 4 × 0.30 A = 1.20 A at 6.3 V, or 7.56 VA. This heater load is unchanged from the prior one-ECC83/one-E88CC-per-channel candidate.

The 180 V follower rail and 250 V gain rails are distinct candidate domains. The total B+ power must be calculated by rail, including dropping-resistor and filter losses; do not multiply the summed current by a single nominal voltage and call it transformer power.

## 9. Safety and verification

- The candidate includes 250 V and 180 V DC rails, a proposed +40 V phono heater elevation, and separate +80 V follower grid-bias references. The heater supply and bias source are not modelled in the current netlist.
- Check heater-cathode limits at cold start, warm-up, shutdown, open heater, loss of B+, loss of the +40 V heater reference and loss of the separate +80 V grid-bias reference.
- Check E88CC follower plate dissipation at high mains, tube spread and no-load conditions.
- Confirm the 470 µF cathode bypass capacitor's leakage, ripple current and failure behavior.
- Keep the MM input and E88CC input grid wiring away from rectifier charging loops, mains transformer flux, relays and Bluetooth RF.
- Verify preamplifier input capacitance with the actual tube, socket, wiring and connector; target no more than 100 pF at the input connector. Add the actual tonearm/interconnect cable capacitance when checking total cartridge loading.
- Run the full `simulation/phono/mm_phono_candidate.cir` in LTspice using the curated models. Verify operating points, gain, RIAA response, overload, grid current, clipping recovery and supply sensitivity.
- Run tolerance analysis including tube-model variation, resistor/capacitor tolerances, input cable capacitance, cartridge source resistance and output load.
- Measure input capacitance, RIAA response, noise, hum and overload on a safely constructed prototype under competent supervision.

No LTspice simulation, physical measurement or qualified safety review has been performed.

## 10. Sources

- JJ Electronic ECC83S datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc83s.pdf
- JJ Electronic E88CC datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf
- Analog Devices, Walt Jung, *Op Amp Applications Handbook*, Section 6-1, Figure 6-9 (passive N1 RIAA network reference): https://www.analog.com/media/en/training-seminars/design-handbooks/Op-Amp-Applications/Section6.pdf
- Norman Koren triode model source: https://www.normankoren.com/Audio/Tubemodspice_article.html
- Curated JJ Koren model source and CC0 license: https://github.com/smalcolmbrown/Koren_Tubes

**Evidence classification:** DC operating points, small-signal gains, Miller capacitance and gain budget are analytical Koren-model calculations. The passive RIAA network is an analytical linear-network calculation. No LTspice run, nonlinear transient simulation, physical measurement or gate approval is claimed.


## 11. Koren common-cathode voltage-reference correction — 2026-11-30T09:46:00+02:00

The common-cathode solver previously used plate-to-ground voltage as the Koren equation's anode input. The subcircuit uses plate-to-cathode voltage. The input E88CC and post-RIAA ECC83S points above have been recalculated using Vpk = Vplate − Vk. The E88CC and ECC83S follower calculations were already using plate-to-cathode voltage and remain unchanged. The corrected total stereo phono B+ current is 32.69 mA and corrected net 1 kHz gain is 41.34 dB. The previous figures are superseded. No SPICE run or physical measurement is implied.


## 11. E88CC input-capacitance manufacturer-data cross-check — 2026-11-30T21:10:00+02:00

The 49.9 pF Miller estimate in Sections 3 and 6 uses the third-party Koren model capacitance parameters (Cgk = 3.7 pF, Cga = 2.3 pF). The JJ E88CC datasheet typical capacitances are Cgk = 3.1 pF and Cga = 1.4 pF. At the same estimated stage voltage gain of 19.1 V/V:

- JJ typical-data estimate: 3.1 + 1.4(1 + 19.1) = 31.24 pF.
- Koren-parameter estimate: 3.7 + 2.3(1 + 19.1) = 49.93 pF.

With the netlist's 50 pF fixed input shunt allowance, the corresponding total estimates are approximately 81.2 pF and 99.9 pF. The 99.9 pF value is not a manufacturer-typical nominal result; it is the estimate using the unvalidated third-party model capacitances. The datasheet values are typical, not guaranteed maximums, and the Koren model values are not validated. Actual tube/socket/relay/layout capacitance and tube spread remain to be established and measured. Do not claim a 100 pF maximum is met from either estimate alone.

This corrects the interpretation of the earlier 49.9 pF estimate without changing the proposed circuit or approving PH-002's capacitance value.


## 12. E88CC heater-cathode polarity correction — 2026-11-30T21:10:00+02:00

The earlier +80 V heater-elevation candidate was incorrectly assessed as compliant. JJ's official E88CC datasheet states U+k/f− = 120 V and U−k/f+ = 60 V: cathode positive relative to heater is limited to 120 V, while cathode negative relative to heater is limited to 60 V.

At the input-triode Q-point, Vk≈2.45 V. With heater elevation +80 V:
\(V_{K-H}=2.45-80=-77.55\ \mathrm{V}\)
This exceeds the −60 V limit by 17.55 V. The previous statement that all nominal H-K values were within limits is withdrawn.

Carry +40 V as a revised phono heater-elevation candidate, independent of the +80 V DC grid reference used by the E88CC and ECC83S followers. At nominal Q-points, Vk−Vh is −37.55 V (E88CC input), +41.65 V (E88CC follower), −38.95 V (ECC83S post-RIAA gain), and +40.76 V (ECC83S final follower). With a center-referenced 6.3 V RMS winding, approximately ±4.45 V peak heater waveform about the reference gives worst absolute differences of 42.0 V, 46.1 V, 43.4 V and 45.2 V respectively. The E88CC input remains within its 60 V negative limit with approximately 18.0 V static-waveform margin.

This is a nominal static candidate screen only. It does not establish startup, shutdown, reference-loss, heater-open/short, insulation, creepage, or single-fault safety. Heater topology and elevation remain unapproved. The LTspice-compatible netlist omits the heater supply; its 80 V VREF is a grid-bias reference, not a heater reference.


## 13. Integrated follower/RIAA source-impedance double-count correction — 2026-11-30

The original integrated gain calculation multiplied the E88CC follower gain **into** the RIAA input impedance by a RIAA transfer that also included a 90 Ω Thevenin source resistance. This counted the follower's output resistance twice.

The corrected reference planes are:
- E88CC follower gain: grid input to the **loaded cathode node**, including the RIAA network input impedance (approximately 10.876 kΩ magnitude at 1 kHz).
- RIAA network transfer: loaded cathode node to ECC83S grid, excluding a second 90 Ω source impedance.

The corrected 1 kHz node-to-grid transfer is 0.099081 (−20.080 dB), versus 0.098270 (−20.152 dB) for the standalone 90 Ω Thevenin-source transfer. The corrected stage gains are +25.618 dB, −0.425 dB, −20.080 dB, +36.536 dB and −0.237 dB, giving **+41.412 dB** net.

At 5.5 mV RMS this gives approximately 0.6471 V RMS at the phono output and 2.046 V RMS after the provisional +10 dB line gain. The earlier +41.34 dB / 0.642 V / 2.03 V integrated values are superseded. No topology, requirement, or circuit value is approved by this correction; no SPICE simulation or physical measurement is implied.


## Final ECC83S follower headroom reassessment — 2026-12-01

The earlier Q4 rejection used a fixed-cathode approximation and incorrectly treated the full grid signal as the Vgk signal. The ECC83S is a cathode follower; its instantaneous Vgk is the grid voltage minus the moving cathode voltage. The corrected phase-resolved calculation in docs/G2_MM_FINAL_FOLLOWER_HEADROOM_FAILURE_SCREEN_REV0_1.md shows the original ECC83S Q4 remains below Vgk=0 for the cited 1 kHz reference and 5× stress cases. The former 0.541 V RMS Q4 grid-input limit is invalid.

**Withdraw the rejection of the ECC83S Q4.** Retain the original ECC83S stage as the reference candidate pending full-band overload, actual source-selector/volume-control loading, noise and tolerance analysis. The parallel ECC99 remains an optional exploratory alternative only; no tube or Q-point is approved.


## E88CC Q2 follower output-resistance correction — 2026-12-01

The earlier reported 89.7 Ω used the approximation \(R_{out}\approx1/g_m\), omitting the finite plate resistance and cathode resistor. For the existing Koren-derived Q2 point (\(g_m=11.14289\,mS\), \(r_p=3.13119\,k\Omega\), \(R_k=6.8\,k\Omega\)), with the plate treated as AC ground, the unloaded small-signal output resistance is:

\[
R_{out}=\frac{1}{g_m+1/r_p+1/R_k}=86.1377\,\Omega
\]

This corrects the operating-point table and the `solve_cf()` reporting calculation. It does not change the Q-point, follower gain equation, integrated loaded-node RIAA transfer or the previously calculated +41.412 dB cascade, because those use the full \(g_m,r_p,R_k\) expression and explicit load. The 90 Ω source resistance retained in the standalone buffered-N1 tolerance study remains a rounded approximation (4.49% above the corrected 86.14 Ω nominal); its stated ±25% sweep includes the corrected value. The actual B+ rail impedance and layout parasitics remain unmodeled.

This is an analytical Koren-model correction, not a tube measurement or SPICE result. The third-party E88CC model mismatch against JJ typical data remains material.
