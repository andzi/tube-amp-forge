# G3 D-026 Input-Load / Passive Tone-Network Output-Resistance Interface Screen

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** Analytical interface bound; no tone topology or component values selected  
**Affected requirements:** PERF-001; G3 passive tone network / D-026 interface

## 1. Objective

Translate the D-026 input-capacitance screening cases into an allowable passive tone-network output-resistance envelope at the 50 kHz upper edge of PERF-001. This is a useful constraint while exact tone-network synthesis remains pending.

## 2. Controlled inputs

The D-026 AC MNA report, revision 0.3, gives equivalent input capacitance at 50 kHz of 8.323 pF nominal and 18.661 pF stress, with a 1 MΩ grid return. The capacitances are effective equivalents of a linearized MNA input admittance, not a guarantee that the true input is a frequency-independent parallel RC.

For this screening calculation only:
- (R_L=1.000\;M\Omega);
- (C_{in}=8.323\;pF) nominal or (18.661\;pF) stress;
- passive tone-network output impedance is approximated as a pure resistance (R_{th});
- frequency is 50.000 kHz;
- loading allocations of 0.10, 0.25 and 0.50 dB are examined. These are analysis allocations, not approved requirements.

The 35.9 pF historical D-023 value is included only as a legacy stress reference; D-023 is rejected and must not be used as the current nominal design load.

## 3. Method

[
Z_L(f)=\left(\frac{1}{R_L}+j2\pi f C_{in}\right)^{-1}
]

[
H_L(f)=\frac{Z_L(f)}{R_{th}+Z_L(f)}
]

[
L(f)=-20\log_{10}|H_L(f)|
]

Solving (L(f)\le L_{max}) for a real (R_{th}\ge0), with (Z_L=a+jb):

[
R_{th,max}=\sqrt{\frac{|Z_L|^2}{10^{-L_{max}/10}}-b^2}-a
]

The Python script evaluates the complex divider directly and independently solves the closed-form resistance limit.

## 4. Results at 50 kHz

| D-026 input case | (C_{eq}) | (R_{th,max}), 0.10 dB | (R_{th,max}), 0.25 dB | (R_{th,max}), 0.50 dB |
|---|---:|---:|---:|---:|
| Nominal | 8.323 pF | 11.159 kΩ | 26.810 kΩ | 50.869 kΩ |
| Stress | 18.661 pF | 9.910 kΩ | 21.473 kΩ | 36.913 kΩ |
| Historical D-023 reference | 35.900 pF | 7.773 kΩ | 15.070 kΩ | 24.021 kΩ |

The D-026 stress case governs. For a provisional 0.10 dB tone-network output-loading allocation, keep the *real-part approximation* of output Thevenin resistance below 9.91 kΩ at 50 kHz. A practical synthesis target should be lower to preserve margin for the network's own response, component tolerances, source impedance, parasitics and the rest of PERF-001.

Illustrative stress-case losses at 50 kHz:

| Assumed (R_{th}) | Additional loading loss |
|---:|---:|
| 1 kΩ | 0.00883 dB |
| 5 kΩ | 0.04701 dB |
| 10 kΩ | 0.10104 dB |
| 15 kΩ | 0.16180 dB |
| 24 kΩ | 0.28723 dB |

Values are calculated by the script; displayed values are rounded.

## 5. Cross-checks

- As (C\to0), the result reduces to a purely resistive divider: (R_{th,max}=R_L(10^{L_{max}/20}-1)). The script checks this limiting case.
- Increasing input capacitance reduces the allowable output resistance, as expected.
- Increasing the permitted loading-loss allocation increases the allowable output resistance.
- Dimensional check: the square-root expression returns ohms because (a), (b), and (|Z_L|) are in ohms.

## 6. Engineering disposition and limitations

This result is an interface constraint for future tone-network synthesis, not a tone-network design. A real passive network generally has a complex, control-position-dependent Thevenin impedance; replacing it with a pure resistor is a screening approximation. The D-026 input admittance is also frequency-dependent, and the MNA report supplies equivalent capacitances at discrete frequencies rather than a complete externally validated impedance model. The exact network must therefore be solved as a complete nodal system with source impedance, all potentiometer sections, fixed R/C elements, D-026 input admittance and switch parasitics.

The proposed 0.10 dB allocation is not part of the approved requirement. PERF-001 remains the total system response requirement of +0/−0.5 dB from 10 Hz to 50 kHz. No topology, control range, turnover frequency, insertion loss or component value is approved by this note.

**Next stage:** recover and transcribe a complete passive network schematic with traceable component values, then derive its full complex loaded transfer and (Z_{out}(f)) at all required control positions. The ESP Figure 3 text source does not expose the component values in its text rendition; its performance claims cannot be used as if they were a complete circuit definition.

No SPICE simulation, physical measurement, requirement verification or gate approval is claimed.

## 7. Reproduction

Run:

`python3 analysis/volume_control/d026_tone_network_rth_interface.py`

Standard-library Python only.

## 8. Sources

1. Project source: `docs/G1_ECC83S_GLOBAL_FEEDBACK_AC_MNA_REV0_3.md`, Section 7 — 50 kHz equivalent input capacitance and stated nominal/stress assumptions.
2. Project requirement: `docs/REQUIREMENTS.md`, PERF-001.
3. Rod Elliott, “Equalisers, The Various Types And How They Work”, updated February 2021, Figure 3 discussion: https://sound-au.com/articles/eq.htm. Used only for the published restricted-range passive topology's qualitative loading context; no component values are inferred from the text.
