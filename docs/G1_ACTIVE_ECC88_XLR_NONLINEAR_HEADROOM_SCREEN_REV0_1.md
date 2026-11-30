# G1 Active ECC88 XLR — Quasi-Static Nonlinear Headroom and THD Screen

**Created:** 2026-11-30T09:56:32+02:00  
**Revision:** 0.1  
**Status:** Preliminary analytical calculation; candidate only, not a design approval  
**Gate:** G1 OPEN  
**Requirements:** OUT-002, OUT-006, OUT-007, OUT-009, PERF-002, PERF-005, PERF-007, PSU-001/002, SAFE-001–004  
**Parent:** `docs/G1_ACTIVE_ECC88_DIFFERENTIAL_PROPOSED_OPERATING_POINT_REV0_1.md`  
**Calculation:** `analysis/xlr/active_ecc88_nonlinear_headroom_screen.py`  
**Tube model:** `simulation/models/JJ_Triodes_Koren.lib`, JJ-E88CC parameters

## 1. Objective

Extend the active ECC88 XLR candidate's small-signal headroom estimate to a nonlinear, quasi-static calculation at the approved 1 V RMS THD test level and the 5 V RMS maximum-output test level.

This is an analytical calculation using the project's third-party Koren model. It is not LTspice/SPICE, a transient simulation with parasitics, a physical measurement, a tube-production guarantee or a compliance result.

## 2. Confirmed requirements and calculation assumptions

### Confirmed requirements

- OUT-002: true-balanced XLR, with both legs carrying equal-and-opposite signals.
- OUT-006: active audio output devices are vacuum tubes only.
- OUT-009: XLR voltage is measured differentially between pins 2 and 3.
- PERF-002: harmonic THD no greater than 0.01% at 1 kHz, 1 V RMS into 10 kΩ.
- PERF-005: at least 5 V RMS at 1 kHz into 10 kΩ at no more than 0.1% THD. The XLR voltage is differential pins 2–3.

### Unapproved candidate assumptions retained

- B+ = 180 V.
- ECC88 differential pair: two 10.0 kΩ plate loads and ideal 16.2272 mA tail current.
- Differential-pair plates directly drive two ECC88 cathode followers.
- Each follower: 10.0 kΩ cathode resistor to signal reference.
- Each output leg: 470 µF series coupling capacitor and 1 MΩ DC return.
- Differential load: 10.0 kΩ between XLR pins 2 and 3.
- Symmetrical odd-mode half-circuit load: 5.0 kΩ in parallel with two 1 MΩ output returns, giving 4.975 kΩ per leg.
- Both triodes and both legs are perfectly matched; no feedback is included.
- At 1 kHz the 470 µF coupling capacitors are approximated as AC shorts for the nonlinear load calculation.

The 180 V rail, tube selection, bias arrangement, coupling values and topology remain proposals. The PSU architecture remains unknown and separate.

## 3. Model and method

The calculation uses the JJ-E88CC Koren parameters in the repository model:

- μ = 35.56
- EX = 1.134
- KG1 = 196.7
- KP = 278.19
- KVB = 300
- VCT = 0

The Koren current equation is evaluated with the correct terminal references:

\[
V_{pk}=V_p-V_k,\qquad V_{gk}=V_g-V_k
\]

For each differential-pair half:

\[
V_p=B^+-I_aR_a
\]

The shared cathode node is solved so that:

\[
I_{a1}+I_{a2}=I_{tail}=16.2272\;mA
\]

For each follower, the instantaneous operating point is solved from:

\[
I_a(V_{pk},V_{gk})=
\frac{V_k}{10\;k\Omega}
+\frac{V_k-V_{k,Q}}{4.975\;k\Omega}
\]

The second term represents the AC load current through the coupling capacitor; it is zero at the quiescent DC point. The output waveform is the difference between the two follower cathode excursions. A Fourier calculation extracts harmonics 2 through 10.

The script uses Python 3, NumPy and SciPy. It is an independent analytical numerical calculation; it does not call an electronic circuit simulator.

## 4. Results

### 4.1 Quiescent point

| Quantity | Differential pair, per triode | Follower, per triode |
|---|---:|---:|
| Anode current | 8.1136 mA | 10.0161 mA |
| Plate voltage | 98.8640 V | 180 V |
| Cathode voltage | 1.9708 V (shared) | 100.1612 V |
| Plate-to-cathode voltage | 96.8932 V | 79.8388 V |
| Plate dissipation | 0.7862 W | 0.7997 W |

The values reproduce the corrected common-cathode operating point in the parent document.

### 4.2 THD at the approved test levels

| Differential output | Required differential input | Calculated H2–H10 THD | Approved limit |
|---:|---:|---:|---:|
| 1.000 V RMS | 0.041409 V RMS | 0.000269% | 0.01% |
| 5.000 V RMS | 0.207086 V RMS | 0.006727% | 0.1% |

At 5 V RMS differential output, the dominant differential harmonic is the third harmonic at approximately 0.3364 mV RMS. The fifth harmonic is approximately 0.000109 mV RMS. Even-order harmonics cancel in the ideal, perfectly symmetrical differential output.

**Important symmetry caveat:** at the 5 V RMS condition, each individual output leg has approximately 0.02154% H2–H10 THD, including about 0.511 mV RMS second harmonic. The ideal differential subtraction cancels that even-order term. Real tube, resistor, load, wiring and output-stage mismatch will reduce cancellation and can convert common-mode/even-order distortion into differential distortion. The differential THD estimate must therefore not be treated as a guaranteed result.

### 4.3 Signal excursions and dissipation at 5 V RMS differential output

| Quantity | Calculated range |
|---|---:|
| Differential-pair plate voltage, each leg | 95.1297–102.5983 V |
| Differential-pair common cathode | 1.9708–1.9715 V |
| Differential-pair current, each triode | 7.7402–8.4870 mA |
| Differential-pair plate dissipation | 0.7789–0.7906 W |
| Follower cathode voltage, each leg | 96.6274–103.6979 V |
| Follower current | 8.9524–11.0807 mA |
| Follower plate-to-cathode voltage | approximately 76.302–83.373 V |
| Follower plate dissipation | 0.7464–0.8455 W |
| Output swing, each leg | approximately 2.5 V RMS / 3.536 V peak |

JJ's E88CC datasheet gives 1.5 W maximum anode dissipation per triode and 20 mA maximum cathode current. The calculated nominal/modelled maxima are below those limits, but the margin does not cover tube spread, ageing, startup, fault conditions or model error. The datasheet limits are not a substitute for worst-case design review.

### 4.4 Output coupling capacitor

For 470 µF at 1 kHz:

\[
|X_C|=\frac{1}{2\pi fC}=0.3386\;\Omega
\]

This is small relative to the 4.975 kΩ odd-mode load, supporting the AC-short approximation for this 1 kHz screen. It does not validate low-frequency response, capacitor ripple current, ESR/ESL, leakage, ageing or DC-fault behavior.

## 5. Interpretation

Within this idealized Koren-model calculation, the active ECC88 candidate has plausible 1 kHz nonlinear headroom for both PERF-002 and PERF-005. The calculated differential THD is below the corresponding limits at both output levels.

That conclusion is limited to the exact assumptions above. In particular:

1. The JJ-E88CC Koren model has a material mismatch against the manufacturer's published typical point (documented in the parent model-validation/correction note). The official JJ plate and transfer curves have not yet been numerically digitized or fitted.
2. The tail source is ideal, so its output impedance, noise, compliance, startup and faults are absent.
3. Tube-section mismatch and resistor tolerance are absent; ideal even-harmonic cancellation is optimistic.
4. The calculation is quasi-static. It excludes tube capacitances, Miller effects, grid current, frequency-dependent feedback, coupling-capacitor parasitics, wiring capacitance, output relay/contact resistance and transient recovery.
5. The 10 kΩ load is the PERF-005 test load, not yet a confirmed minimum normal operating load.
6. PERF-007's XLR output-impedance definition remains unresolved (per leg versus differential). The parent small-signal estimate is around 177–180 Ω differential before feedback and therefore does not establish compliance with a 150 Ω interpretation.

## 6. Next verification work

- Numerically digitize JJ E88CC plate and transfer curves and quantify model residuals around both proposed operating regions.
- Replace the ideal tail source with a fully specified circuit and include its finite impedance, reference noise and startup/fault behavior.
- Add tube and resistor mismatch; quantify even-harmonic conversion into differential output.
- Include the coupling capacitors, output returns, connector/relay resistance and realistic load/cable capacitance.
- Run a documented LTspice DC/AC/transient analysis with model provenance, simulator version, netlist, directives, logs and raw data.
- Verify THD with the approved 10 Hz–200 kHz analyzer method at 1 kHz, then complete the 20 Hz and 20 kHz checks.
- Resolve output impedance and CMRR definitions before selecting or approving an XLR topology.

## 7. Evidence and limitations

**Performed:** analytical numerical solution of the Koren DC current law over a sinusoidal input cycle; Fourier extraction of harmonics 2–10; recalculation of instantaneous currents and plate dissipation; script execution and read-back verification.

**Not performed:** LTspice/SPICE simulation, Monte Carlo, JJ curve digitization, tube matching, physical measurement, safety review, hardware work, component selection, PSU architecture selection, topology approval or gate closure.

G1 remains OPEN.
