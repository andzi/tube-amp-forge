# G3 — 50 kOhm Binary T-Pad All-Code Thermal-Noise Analysis

**Revision:** 0.1  
**Recorded:** 2026-12-01  
**Status:** Analytical calculation; proposed attenuator only  
**Gate:** G3 line/control/tone — OPEN  
**Calculation:** `analysis/volume_control/tpad_all_code_noise.py`

## 1. Objective

Determine whether the proposed seven-section 50 kΩ binary T-pad ladder has a code-dependent output thermal-noise penalty across all 128 attenuation states, and correct the scope of the existing maximum-volume noise estimate.

## 2. Model and assumptions

- Seven matched T sections: 0.5, 1, 2, 4, 8, 16 and 32 dB.
- Each section is either inserted or bypassed, producing 128 codes and 0–63.5 dB in 0.5 dB increments.
- Each inserted section uses the exact matched T equations already specified in `docs/G3_VOLUME_CONTROL_COMPARISON.md`, Section 9.
- The T-pad is driven from a 50 kΩ Thevenin source and terminated in 50 kΩ.
- The source's 50 kΩ Thevenin resistance is the documented fixed series resistor with the upstream ideal source set to zero.
- Output termination is the 50 kΩ buffer input resistance.
- All resistors are at 290 K; relays are ideal shorts/isolators.
- Parasitic capacitance/inductance, relay contact resistance, resistor tolerances, temperature gradients, tube noise and buffer input noise are excluded.

## 3. Calculation

For each code, the script contracts bypassed section nodes, builds the resistor-network nodal conductance matrix, injects a 1 A test current at the output, and solves for output voltage. The resulting voltage is the output Thevenin resistance.

For a matched T section, the input and output image impedances are both (Z_0=50\,k\Omega). Cascading any combination of matched sections therefore preserves 50 kΩ looking into the ladder from either end. With the source set to zero, the output sees 50 kΩ looking back through the ladder/source termination, in parallel with the 50 kΩ output termination:

\[
R_{th,out}=50\,k\Omega\parallel50\,k\Omega=25\,k\Omega
\]

The passive-network equilibrium relation then gives:

\[
e_n=\sqrt{4kTR_{th,out}}
\]

At (T=290\,K):

\[
e_n=20.0097\,nV/\sqrt{Hz}
\]

For a white-noise integration over 20 Hz–20 kHz:

\[
V_{n,rms}=e_n\sqrt{20000-20}=2.8284\,\mu V
\]

## 4. Results and independent cross-check

An independent nodal solution was evaluated for all 128 relay codes, contracting bypassed sections exactly (no artificial low-resistance bypass approximation).

| Result | Value |
|---|---:|
| Codes evaluated | 128 |
| Attenuation range | 0–63.5 dB |
| Minimum calculated output Thevenin resistance | 24,999.999999999978 Ω |
| Maximum calculated output Thevenin resistance | 25,000.000000000167 Ω |
| Analytical matched-network value | 25,000 Ω |
| Maximum numerical deviation | 1.7×10⁻¹⁰ Ω |
| Output noise density at 290 K | 20.0097 nV/√Hz |
| Integrated 20 Hz–20 kHz noise | 2.8284 µV RMS |

The independent analytical result and the all-code nodal result agree to numerical precision. This is a calculation cross-check, not an LTspice simulation or physical measurement.

## 5. Engineering interpretation

1. Under the exact matched, equal-temperature assumptions, the total output-referred thermal noise of the complete source–T-pad–termination network is independent of attenuation code. The inserted pad resistors do generate thermal noise, but their contribution combines with the source-termination noise so that the network's output noise remains (4kT\times25\,k\Omega).
2. The 2.8284 µV RMS value is therefore not merely the maximum-volume fixed 50 kΩ series resistor contribution. It is the equilibrium noise of the complete ideal matched network, including the source termination, whichever T sections are inserted, and the 50 kΩ output termination.
3. At maximum volume, all seven sections are bypassed and the result reduces to the familiar (50\,k\Omega\parallel50\,k\Omega) output resistance.
4. The value is referred to the volume-buffer input. The existing provisional gain figures in Section 11 of `docs/G3_VOLUME_CONTROL_COMPARISON.md` can be used to translate it to the output connector, but those gains and the downstream noise budget remain provisional.
5. The code-invariance conclusion does not hold automatically if the source resistance, buffer input resistance, section impedances, resistor temperatures or relay topology depart materially from the matched assumptions.

## 6. Limitations and required follow-on

- Include real relay contact resistance, bypass-path resistance, off-branch capacitance and wiring parasitics.
- Use actual source impedance versus frequency for phono, source selector and line inputs.
- Use measured/guaranteed buffer input resistance and capacitance over operating conditions.
- Add buffer tube and grid-network noise, then tone-network and line-stage noise at a common output reference plane.
- Perform frequency-dependent noise analysis once parasitics and real impedances are known.
- Verify switching transients, crosstalk and channel tracking separately; this thermal-noise result does not address them.

No SPICE simulation, physical measurement, hardware test or architecture approval is claimed.

## 7. Provenance

Calculation script: `analysis/volume_control/tpad_all_code_noise.py`.  
Existing candidate topology and nominal resistor values: `docs/G3_VOLUME_CONTROL_COMPARISON.md`, Section 9.  
Existing maximum-volume noise budget: same document, Section 11.

**Evidence classification:** analytical calculation, independently cross-checked nodal solution, explicit assumptions and engineering interpretation.
