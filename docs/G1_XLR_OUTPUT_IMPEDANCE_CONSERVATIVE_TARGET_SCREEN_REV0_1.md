# XLR Output-Impedance Conservative Design Target Screen

**Revision:** 0.1  
**Created:** 2026-11-30T10:50:31+02:00 (Europe/Vilnius)  
**Status:** Engineering-selected working target under user's delegated engineering authority; verification open  
**Gate:** G1 architecture / G4 output interface  
**Requirements:** OUT-002, OUT-006, OUT-007, OUT-009, OUT-010, PERF-007  
**Evidence class:** Analytical scalar feedback screen using the existing preliminary active-ECC88 small-signal estimate. Not SPICE, measurement, or a verified circuit result.

## 1. Decision objective

PERF-007 specifies output impedance no greater than 150 Ω from 20 Hz to 20 kHz but does not state whether the XLR value is per leg or differential. The user has delegated engineering choices to the assistant. Rather than relying on one interpretation, carry a stricter target that satisfies both interpretations when the output legs are symmetrical.

## 2. Engineering-selected target

For each XLR channel, design toward:

- Per-leg small-signal output impedance: **≤60 Ω** from 20 Hz to 20 kHz, measured from each signal pin to the defined signal reference under the specified common-mode condition.
- Differential output impedance between pins 2 and 3: **≤120 Ω** over the same band.
- Both legs remain actively driven, equal-amplitude and opposite-phase.
- The per-leg and differential results, common-mode impedance, amplitude balance and phase balance are all to be reported separately.

For two symmetrical legs, the first-order differential source impedance is the sum of the two leg impedances:

\[
Z_{out,diff}\approx Z_{out,leg+}+Z_{out,leg-}
\]

Thus 60 Ω per leg gives approximately 120 Ω differential. The 60 Ω target is below the 150 Ω requirement under either interpretation and leaves 20% numerical margin to 150 Ω for the differential measurement.

This is an engineering design target, not a change to PERF-007 and not a claim that the current candidate meets it.

## 3. Feedback screening calculation

The existing active-ECC88 candidate's preliminary first-order estimate is approximately 177–180 Ω differential open-loop, or approximately 88.5–90 Ω per leg under ideal symmetry.

For scalar negative feedback:

\[
Z_{out,CL}\approx\frac{Z_{out,OL}}{1+T}
\]

To reduce a 90 Ω per-leg estimate to 60 Ω:

\[
T\geq\frac{90}{60}-1=0.50
\]

The equivalent differential calculation is:

\[
T\geq\frac{180}{120}-1=0.50
\]

Therefore a loop-gain magnitude of at least 0.5 (approximately −6 dB return-ratio magnitude) is a preliminary minimum screen at each frequency where the target is to be met. This scalar relation is not a feedback design and does not establish stability. The real two-leg circuit must be analyzed as a multi-loop/common-mode/differential-mode system.

## 4. Design consequences

- Carry a tube-only active ECC88 differential driver with two tube cathode-follower output legs as the leading XLR topology.
- Include a defined global or local feedback implementation capable of meeting the 60 Ω per-leg / 120 Ω differential target.
- Do not use the ideal symmetric Koren THD result as proof of performance; the tube model, tail source, tube spread, resistor mismatch, output parasitics and feedback loop all remain to be validated.
- The LL1970 transformer option remains a fallback comparison, but its low-frequency flux/distortion evidence and feedback loop require further work before it can displace the active candidate.
- Verify output impedance using injected test current or an equivalent calibrated method at 20 Hz, 1 kHz and 20 kHz, with both differential and per-leg/common-mode conditions documented. Extend the sweep across the full 20 Hz–20 kHz range.

## 5. Limitations and unresolved items

- The 177–180 Ω differential open-loop value is a preliminary small-signal estimate, not a measured result.
- The approximate half-value per leg assumes symmetry and does not cover common-mode impedance or mismatch.
- Feedback loop gain and phase have not been simulated or measured.
- No output-stage schematic has been frozen.
- Tube variation, ageing, parasitic capacitance, cable load, relay/contact resistance and output protection components remain to be included.
- This note does not close PERF-007 or G1/G4.

## 6. Safety

The XLR stage remains a hazardous B+ circuit. Output impedance targets do not establish protection against DC faults, insulation failures or stored energy. Complete the output DC-fault, muting, connector fault, heater-to-cathode, thermal and single-fault reviews before design freeze. Protective earth shall remain bonded.

## 7. Verification plan

1. Freeze a complete differential output-stage schematic and component set.
2. Validate the ECC88 model over the actual operating region and replace the ideal tail source.
3. Run LTspice AC analysis for differential-mode and common-mode output impedance, including loop gain and stability margins.
4. Sweep tube and resistor tolerances and realistic output/cable capacitance.
5. Measure both leg-to-reference and pin-2-to-pin-3 output impedance on hardware with a documented fixture and calibration.
6. Confirm ≤60 Ω per leg and ≤120 Ω differential from 20 Hz to 20 kHz; report the actual conditions and uncertainty.

No simulation, measurement, or safety review is claimed by this document.
