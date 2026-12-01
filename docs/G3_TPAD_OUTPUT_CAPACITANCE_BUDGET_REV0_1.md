# G3 — 50 kΩ Binary T-Pad Output-Capacitance Budget

**Revision:** 0.1  
**Recorded:** 2026-12-01  
**Status:** Analytical interface constraint; proposed attenuator remains unfrozen  
**Gate:** G3 line/control/tone — OPEN  
**Calculation:** `analysis/volume_control/tpad_output_capacitance_budget.py`

## 1. Objective

Derive the maximum lumped capacitance that may appear at the output of the proposed 50 kΩ matched T-pad before its loading produces a specified additional high-frequency attenuation.

## 2. Inputs and assumptions

- Exact matched seven-section T-pad, 50 kΩ source and 50 kΩ resistive load.
- From the all-code nodal analysis, output Thevenin resistance is 25 kΩ for every attenuation code under these ideal matched conditions.
- Lumped capacitance is placed directly at the T-pad output/buffer input node, in parallel with the 50 kΩ termination.
- First-order single-pole approximation; no relay/wiring distributed parasitics or buffer input conductance variation.
- 20 kHz is the upper frequency used for this interface-only screen.
- 0.1 dB and 0.25 dB are engineering allocation examples; 0.5 dB is the entire PERF-001 magnitude allowance and must not be allocated wholly to this one interface.

## 3. Calculation

For output Thevenin resistance (R_{th}=25\,k\Omega) and shunt capacitance (C):

\[
|H(f)|=\frac{1}{\sqrt{1+(2\pi fR_{th}C)^2}}
\]

The positive insertion-loss magnitude in dB is:

\[
L(f)=10\log_{10}\left[1+(2\pi fR_{th}C)^2\right]
\]

Solving for capacitance at a specified loss (L_{max}):

\[
C_{max}=\frac{\sqrt{10^{L_{max}/10}-1}}{2\pi fR_{th}}
\]

## 4. Results at 20 kHz

| Additional loss allocation | Maximum total output capacitance |
|---:|---:|
| 0.10 dB | 48.58 pF |
| 0.25 dB | 77.48 pF |
| 0.50 dB | 111.19 pF |

Illustrative sensitivity:

| Total output capacitance | Additional loss at 20 kHz |
|---:|---:|
| 20 pF | 0.0171 dB |
| 30 pF | 0.0384 dB |
| 35.9 pF | 0.0549 dB |
| 50 pF | 0.1059 dB |
| 100 pF | 0.4088 dB |

The 35.9 pF row is a numerical sensitivity point only; it is not asserted to be the E88CC volume-buffer input capacitance.

## 5. Engineering interpretation

- To reserve no more than 0.1 dB of response error for the volume-control output interface, the sum of buffer input capacitance, relay off-state capacitance, PCB/wiring capacitance and measurement/load capacitance should be no greater than approximately 48.6 pF in this simple model.
- The 0.5 dB result is the complete PERF-001 allowance, not a recommended interface budget. Tone response, coupling components, source impedance and all other stages also consume response margin.
- The capacitance constraint is code-independent only for the ideal matched network whose output resistance remains 25 kΩ. Real contact resistance, unequal terminations and frequency-dependent parasitics can make it code-dependent.
- The actual E88CC buffer input capacitance and the relay/layout capacitance must be obtained from the selected tube operating point, circuit, relay datasheets and physical layout.

## 6. Limitations and next work

This is a one-pole lumped-capacitance calculation, not a complete AC simulation. It omits grid Miller capacitance variation, relay capacitance matrices, wiring inductance, distributed effects, source/buffer impedance versus frequency and the downstream buffer's gain/phase response. No SPICE simulation, physical measurement or design approval is claimed.

**Evidence classification:** analytical calculation, explicit interface assumptions and proposed engineering allocation.
