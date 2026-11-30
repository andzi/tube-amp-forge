# G1 MPSA42 Tail-Sink — Bias Tolerance and Temperature Sensitivity Screen

**Created:** 2026-11-30  
**Revision:** 0.1  
**Status:** Preliminary analytical sensitivity calculation; no bias circuit or supply approved  
**Gate:** G1 OPEN  
**Requirements:** SYS-002, OUT-002, OUT-006, OUT-007, PERF-007, PSU-001/002, SAFE-001–004  
**Parent:** `docs/G1_ECC88_TAIL_SINK_POLARITY_CORRECTION_AND_NPN_SCREEN_REV0_1.md`; `docs/G1_MPSA42_TAIL_SINK_MODEL_OUTPUT_RESISTANCE_SCREEN_REV0_1.md`  
**Manufacturer source:** onsemi, *MPSA42, MPSA43*, Rev. 8, February 2013, https://www.onsemi.com/download/data-sheet/pdf/mpsa42-d.pdf

## 1. Objective

Quantify first-order tail-current sensitivity for the illustrative emitter-degenerated NPN sink. This is a deterministic corner screen, not a statistical Monte Carlo, guaranteed device tolerance, or approved supply design.

## 2. Nominal candidate point

Per channel:
- (I_C=16.227\;mA)
- (V_B=+0.700\;V)
- assumed (V_{BE}=0.700\;V)
- (V_E=0\;V)
- provisional (V_{NEG}=-5.000\;V)
- (R_E=296.3\;\Omega), nominal
- reference transistor current gain assumption (β=25)

The first-order set equation is:

\[
I_C\approx\frac{V_B-V_{BE}-V_{NEG}}{R_E}\frac{\beta}{\beta+1}
\]

The nominal resistor was calculated to produce 16.227 mA at β=25 and the assumed 0.700 V (V_{BE}).

## 3. Beta sensitivity

Holding the nominal emitter current fixed at 16.876 mA:

| Assumed β | Calculated collector current | Deviation from target |
|---:|---:|---:|
| 25 | 16.227 mA | 0% |
| 40 | 16.464 mA | +1.46% |
| 60.596 | 16.602 mA | +2.31% |

The β=60.596 value is the BF model parameter in the third-party Central Semiconductor model, not a guaranteed DC gain at this current. The table isolates base-current error and does not model beta roll-off, temperature or Early effect.

The onsemi datasheet gives hFE test points at 1 mA, 10 mA and 30 mA, not a guaranteed minimum at 16.227 mA. Consequently, this table is a sensitivity illustration, not a production bound.

## 4. Independent first-order set-point sensitivities

For the nominal 5.000 V across (R_E), the local sensitivity is:

[
\frac{\Delta I}{I}\approx
\frac{\Delta(V_B-V_{BE}-V_{NEG})}{5.000\;V}
-\frac{\Delta R_E}{R_E}
\]

| Variable | Illustrative deviation | Approximate current effect | Status |
|---|---:|---:|---|
| Negative rail | ±0.100 V (±2% of 5 V) | ∓2.00% | Assumed rail tolerance, not PSU specification |
| Base reference | ±10 mV | ±0.20% | Assumed reference tolerance |
| (V_{BE}) | ±50 mV | ∓1.00% | Sensitivity only; not a guaranteed MPSA42 bound |
| Emitter resistor | ±1% | approximately ∓1.00% | Assumed resistor tolerance |
| β | 25 to 40 | +1.46% | As calculated in Section 3 |

Sign convention: increasing (V_B) or making (V_{NEG}) more negative increases current; increasing (V_{BE}) or increasing (R_E) decreases current.

## 5. Temperature sensitivity

For a first-order silicon BJT estimate, use an explicitly assumed (V_{BE}) temperature coefficient of −2.0 mV/°C around the nominal operating point. This is a generic engineering approximation, not an onsemi guaranteed MPSA42 coefficient and not a substitute for the manufacturer's temperature curves.

If the base reference and negative rail do not track temperature, a +50 °C junction-temperature change would reduce (V_{BE}) by approximately 100 mV:

[
\Delta I/I\approx+0.100/5.000=+2.0\%
]

A −50 °C change would give approximately −2.0% by the same local linear approximation. This ignores changes in β, resistor temperature coefficient, reference drift, rail drift, thermal coupling and self-heating. The actual transistor junction temperature is not equal to ambient and must be solved from device dissipation and package thermal data.

A practical reference may deliberately track (V_{BE}), but that requires a defined sensor/device arrangement and thermal coupling. It must not be assumed that an arbitrary zener or IC reference compensates the transistor's temperature drift.

## 6. Combined corner screen

For an intentionally conservative arithmetic illustration, add the magnitudes of:
- beta shift from 25 to 40: 1.46%;
- negative-rail tolerance: 2.00%;
- base-reference tolerance: 0.20%;
- (V_{BE}) deviation of 50 mV: 1.00%;
- emitter-resistor tolerance: 1.00%;
- temperature-induced (V_{BE}) shift for ±50 °C: 2.00%.

The sum is approximately 7.66% worst-direction deviation from the nominal set point, before interactions and other omitted effects. It is not a statistical confidence interval or a guaranteed production worst case because the assumed VBE and temperature bounds are not manufacturer guarantees. It demonstrates that the simple fixed-reference bias is not yet a controlled-current design.

## 7. Design implications

1. A fixed 0.700 V base reference is not sufficiently specified to claim a stable 16.227 mA tail current.
2. Rail tolerance, reference tolerance and (V_{BE}) temperature drift all act directly on the 5 V emitter-resistor drop.
3. Increasing the emitter-resistor voltage drop would reduce percentage sensitivity to a fixed millivolt error, but requires a more negative rail and increases dissipation/headroom burden.
4. A temperature-tracking reference or closed-loop current regulator may reduce set-point drift, but adds complexity, noise and possible compliance penalties.
5. The base reference's AC impedance and noise must be included in the tail impedance calculation. A low DC tolerance alone does not establish low-noise CMRR.
6. No rail voltage, reference topology, resistor value or current-control architecture is selected by this screen.

## 8. Required next work

- Compare a simple reference-plus-emitter-resistor sink with a temperature-tracking bias and a regulated current sink.
- Use guaranteed datasheet limits and manufacturer temperature curves where available; do not treat typical curves as production limits.
- Calculate worst-case startup and sequencing with B+, the negative rail and the reference.
- Evaluate base-reference noise and impedance over 20 Hz–20 kHz and its effect on differential CMRR.
- Revisit Wilson/cascode alternatives only with explicit schematics and minimum compliance calculations.
- Complete the full ECC88 operating-point and mismatch analysis after the current sink is characterized.

## 9. Verification status

**Performed:** analytical beta sensitivity, local rail/reference/VBE/resistor sensitivity, and an explicitly assumed temperature-coefficient screen.

**Not performed:** guaranteed tolerance analysis, statistical Monte Carlo, thermal simulation, SPICE simulation, physical measurement, safety review, hardware work, component selection, PSU architecture selection or topology approval.

G1 remains OPEN.
