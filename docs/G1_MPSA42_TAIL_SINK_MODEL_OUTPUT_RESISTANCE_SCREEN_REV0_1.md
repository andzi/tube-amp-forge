# G1 MPSA42 Tail-Sink — SPICE Model Provenance and Output-Resistance Screen

**Created:** 2026-11-30  
**Revision:** 0.1  
**Status:** Preliminary model-parameter calculation; no SPICE simulation or device validation performed  
**Gate:** G1 OPEN  
**Requirements:** SYS-002, OUT-002, OUT-006, OUT-007, PERF-007, PSU-001/002, SAFE-001–004  
**Parent:** `docs/G1_ECC88_TAIL_SINK_POLARITY_CORRECTION_AND_NPN_SCREEN_REV0_1.md`  
**Manufacturer datasheet:** onsemi, *MPSA42, MPSA43*, Rev. 8, February 2013, https://www.onsemi.com/download/data-sheet/pdf/mpsa42-d.pdf  
**Model source:** Central Semiconductor MPSA42 SPICE model, revision A, dated 2010-08-12, mirrored in SUWS/morse-practice-oscillator repository: https://github.com/SUWS/morse-practice-oscillator/blob/master/LTSpice/MPSA42.LIB

## 1. Purpose

Estimate whether a real transistor model might support the emitter-degenerated NPN tail sink's first-order output-resistance requirement. This is a parameter-based analytical screen, not an LTspice simulation, a manufacturer guarantee for onsemi's MPSA42, or a physical measurement.

## 2. Model provenance and limitation

The cited model file identifies its developer as **Central Semiconductor Corp.**, item MPSA42, date 2010-08-12, revision A. The relevant Gummel-Poon parameters include:

| Parameter | Model value | Meaning |
|---|---:|---|
| BF | 60.596 | Forward beta model parameter |
| VAF | 9.2909 V | Forward Early-voltage model parameter |
| IKF | 20.7 mA | Forward beta high-current roll-off parameter |
| CJC | 9.8356 pF | Zero-bias collector-base junction capacitance parameter |
| VJC | 0.35 V | Collector-base junction potential parameter |
| MJC | 0.28065 | Collector-base junction grading coefficient |

This is a third-party device model mirrored in a project repository, not an onsemi-issued model. Its transfer characteristics, beta, Early effect, capacitances and temperature behavior have not been validated against onsemi production data or a measured sample. onsemi's Rev. 8 datasheet provides a 300 V MPSA42 VCEO rating and hFE test points, but it does not specify VAF or guaranteed small-signal output resistance. The model must therefore be treated as one sensitivity case, not a component specification.

## 3. DC operating point used

From the corrected NPN tail-sink screen, per channel:

- (I_C=16.227\;mA)
- (V_C=1.9708\;V)
- (V_B=0.700\;V)
- (V_{CE}=1.9708\;V), because the illustrative emitter is at 0 V
- (R_E=296.3\;\Omega), unbypassed
- conservative analytical β assumption = 25
- (g_m=I_C/V_T=0.6277\;S), using (V_T=25.85\;mV) at 25 °C

The emitter-degeneration factor used previously is:

\[
F=1+(g_m+1/r_\pi)R_E
=1+g_m(1+1/\beta)R_E
\]

\[
F\approx194.4
\]

## 4. Model-based intrinsic output resistance

For a first-order Early-effect screen:

\[
r_o\approx\frac{V_{AF}+V_{CE}}{I_C}
\]

Using the Central Semiconductor model's (V_{AF}=9.2909\;V):

\[
r_o\approx\frac{9.2909+1.9708}{0.016227}
\approx694.0\;\Omega
\]

The emitter-degenerated output resistance is then approximately:

\[
R_{tail,DC}\approx F r_o+R_E
\]

\[
R_{tail,DC}\approx194.4(694.0)+296.3
\approx135.2\;k\Omega
\]

This model-based estimate is above the 50.0 kΩ first-order 60 dB CMRR sizing threshold, but below the 0.5 MΩ investigation target. Using the ECC88 candidate (g_m=10.001\;mS):

\[
CMRR_{1st}\approx20\log_{10}(2g_mR_{tail})
\approx68.6\;dB
\]

This is not a predicted or simulated complete-stage CMRR. It excludes ECC88 and resistor mismatch, base-reference impedance/noise, transistor spread, thermal gradients, wiring, layout and other frequency-dependent effects.

## 5. First-order capacitance screen at 20 kHz

The model gives (C_{JC}=9.8356\;pF), (V_{JC}=0.35\;V), and (M_{JC}=0.28065). With a nominal collector-base reverse bias of approximately 1.271 V:

\[
C_{JC,eff}\approx\frac{C_{JC}}{(1+V_R/V_{JC})^{M_{JC}}}
\approx6.40\;pF
\]

At 20 kHz:

\[
|X_{CJC}|=\frac{1}{2\pi fC}\approx1.244\;M\Omega
\]

Treating this capacitance as a simple shunt to an AC-grounded base gives:

\[
R_{tail,20k}\approx135.2\;k\Omega\parallel1.244\;M\Omega
\approx122.0\;k\Omega
\]

The corresponding first-order CMRR screen is approximately 67.7 dB. This simplified calculation does not include the full transistor hybrid-π network, base-reference impedance, emitter-node coupling, board parasitics or the full differential-pair AC circuit. It is not a substitute for AC simulation with a validated model.

## 6. Interpretation

| Screen | Model-based estimate | Disposition |
|---|---:|---|
| 51.3 kΩ minimum first-order tail-impedance screen | 135.2 kΩ at low frequency; about 122.0 kΩ at 20 kHz in the simple capacitance screen | Passes this one unvalidated model case only |
| 0.5 MΩ investigation target | Not reached | Fails this model case |
| Complete XLR CMRR | Not calculated | Open |
| Guaranteed MPSA42 output resistance | Not specified by datasheet | Not established |

The model's VAF is low enough that emitter degeneration is helpful but does not reach the 0.5 MΩ investigation target. A Wilson or cascode might raise output resistance, but the available tail-node compliance is only about 1.97 V; no such topology should be adopted until a specific circuit demonstrates adequate minimum compliance and startup/fault behavior.

## 7. Required validation

1. Obtain the exact model file from its source and archive it in the project only if licensing permits; preserve its original text and checksum.
2. Identify whether onsemi provides an official MPSA42 model for the exact ordering code; do not silently substitute a third-party model.
3. Compare the model's hFE and VBE behavior with onsemi datasheet plots at the intended current and temperature.
4. Obtain or measure output curves around (I_C=16.2\;mA), (V_{CE}\approx2.0\;V), with a qualified, current-limited test fixture; no unsafe live probing is implied.
5. Run LTspice DC operating-point and small-signal AC sweeps only after model provenance and topology are frozen for the test. Preserve the exact model, netlist, simulator version, directives, logs, raw data and plots.
6. Recalculate complete-stage CMRR with tube and resistor mismatch and tail-source impedance over 20 Hz–20 kHz.

## 8. Verification status

**Performed:** source inspection of the Central Semiconductor model text; arithmetic using its VAF and CJC parameters; first-order output-resistance and CMRR estimates.

**Not performed:** LTspice simulation, model fitting/validation, transistor curve digitization, physical measurement, temperature sweep, Monte Carlo, safety review, hardware work, component selection or topology approval.

G1 remains OPEN.


## Operating-point correction — 2026-11-30T09:46:00+02:00

The ECC88 common-cathode voltage was recalculated with the Koren equation evaluated at plate-to-cathode voltage. The corrected candidate node is 1.9708 V at 16.2272 mA total tail current. Any earlier 2.0284 V references in this note are superseded. These tail-device calculations remain preliminary model-based screens and do not approve a topology or PSU rail.
