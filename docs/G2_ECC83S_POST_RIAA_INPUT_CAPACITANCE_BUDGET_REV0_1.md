# G2 — ECC83S Post-RIAA Grid Input-Capacitance Budget

**Revision:** 0.1  
**Recorded:** 2026-12-01  
**Status:** Analytical capacitance estimate and uncertainty budget; proposal only  
**Gate:** G2 PHONO MM/MC — OPEN

## 1. Objective

Audit the 170 pF post-RIAA ECC83S grid capacitance used by the buffered N1 RIAA model. Separate manufacturer-typical intrinsic capacitance, Miller multiplication, third-party Koren model capacitance and socket/layout allowance so the value is not mistaken for a JJ guaranteed maximum or a measured input capacitance.

This is the ECC83S post-RIAA gain-stage grid. It is not the MM cartridge input capacitance.

## 2. Source data

The official JJ ECC83S datasheet lists, for both triode systems:
- grid-to-cathode capacitance Cgk = 1.6 pF;
- grid-to-anode capacitance Cga = 1.7 pF;
- anode capacitance Ca = 0.33 pF.

Source: JJ Electronic, ECC83S manufacturer datasheet, official PDF, https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc83s.pdf

These are typical datasheet values, not guaranteed maximums or production tolerance limits.

The project's third-party Koren ECC83S model in `analysis/phono/mm_stage_operating_point.py` uses:
- Cgk = 2.3 pF;
- Cga = 2.4 pF;
- Ca = 0.9 pF.

These are model parameters, not JJ manufacturer guarantees.

## 3. Miller estimate at the candidate Q3 gain

The reference ECC83S Q3 stage has a Koren-derived small-signal gain of 67.1094 V/V at 1 kHz with the 1 MΩ Q4 grid-return candidate. The first-order Miller estimate is:

`Cin ≈ Cgk + Cga × (1 + |Av|)`

### Manufacturer-typical capacitances

[
C_{in,JJ}=1.6 + 1.7 × (1 + 67.1094) = 117.386 pF
]

### Third-party Koren model capacitances

[
C_{in,Koren}=2.3 + 2.4 × (1 + 67.1094) = 165.763 pF
]

The existing 170 pF lumped grid-load assumption is therefore close to the Koren-derived intrinsic Miller estimate. It is not the Miller estimate from JJ typical capacitances alone.

## 4. Explicit interpretation of the 170 pF network model

To retain the existing 170 pF network model while making its provenance explicit:

| Quantity | Capacitance |
|---|---:|
| JJ-typical first-order Miller estimate | 117.386 pF |
| Additional parasitic allowance implicit in 170 pF | 52.614 pF |
| Existing lumped model value | 170.000 pF |
| Third-party Koren intrinsic Miller estimate | 165.763 pF |

The 52.214 pF remainder is an assumed allowance for socket, wiring, layout and other shunt parasitics. It has not been measured or bounded from a physical layout. It must not be presented as a verified parasitic value.

The actual Q3 gain is frequency-dependent and the Miller expression is a first-order approximation. The complete complex stage model, including grid/anode capacitance, plate-node impedance, following load and wiring, is required for final response prediction.

## 5. Effect on the low-impedance buffered N1 candidate

Using the corrected 86.1377187 Ω E88CC Q2 source resistance, existing RIAA values (10.2 kΩ, 806 Ω, 293 nF, 100 nF), 22 µF/2.2 µF coupling capacitors, 1 MΩ grid return and 10 pF source-node capacitance:

| Total ECC83S grid capacitance | 1 kHz insertion loss | Maximum normalized error, 10 Hz–50 kHz |
|---:|---:|---:|
| 117.786 pF (JJ typical Miller, zero added parasitic) | −20.14611 dB | 0.03217 dB |
| 137.386 pF | −20.14701 dB | 0.03296 dB |
| 157.386 pF | −20.14746 dB | 0.03337 dB |
| 167.386 pF | −20.14837 dB | 0.03417 dB |
| 170.000 pF (current nominal lumped assumption) | −20.14849 dB | 0.03428 dB |
| 204.000 pF (upper sensitivity point) | −20.15004 dB | 0.03565 dB |

For this low-impedance RIAA drive, the 117.386-to-170 pF difference changes the maximum normalized response error by approximately 0.002124 dB. The loading assumption is therefore not a dominant nominal RIAA-error term in this candidate, although it remains relevant to exact transfer, phase, gain and interface accounting.

These are linear-network calculations only. They do not prove the actual ECC83S grid capacitance or layout parasitic value.

## 6. Updated Monte Carlo capacitance envelope

The standalone buffered-N1 Monte Carlo now uses an explicit total grid-capacitance envelope of 117.386–204 pF, uniform by assumption:
- lower endpoint: JJ-typical intrinsic Miller estimate with zero additional parasitic allowance;
- nominal design point: 170 pF;
- upper endpoint: 170 pF plus the former +20% sensitivity bound.

The 0–86.614 pF additional-parasitic interval is an engineering uncertainty envelope, not a measured distribution. The resulting 5,000-trial statistics are recorded in:
- `analysis/riaa/buffered_n1_ac_monte_carlo.py`;
- `docs/G2_MM_INTERSTAGE_BUFFER_COMPARISON.md`;
- `docs/G2_BUFFERED_N1_RIAA_INDEPENDENT_AUDIT_REV0_1.md`.

The other Monte Carlo distributions remain as recorded there. The run is a linear-network sensitivity study, not a correlated tube-population Monte Carlo or worst-case guarantee.

## 7. Engineering disposition

- Retain 170 pF as the provisional lumped total grid-load value for the current buffered N1 candidate, but label it as a conservative Koren-nearby estimate plus unverified parasitic allowance.
- Use 117.786 pF as the JJ-typical first-order intrinsic Miller comparison point, not as a guaranteed minimum.
- Do not claim that 52.214 pF of socket/layout capacitance exists; measure or calculate it from the actual layout.
- Do not treat either datasheet typical capacitance or Koren model capacitance as a guaranteed production bound.
- The standalone N1 Monte Carlo now spans the JJ-typical lower comparison point through 204 pF, but its uniform distribution is an assumed uncertainty model.
- The PH-001 requirements baseline specifies 3180/318/75 µs but does not state a numerical maximum RIAA response error. This report does not assign one.

## 8. Required next evidence

1. Confirm the final Q3 operating point and actual gain under its complete source and load.
2. Model the ECC83S grid/anode/cathode capacitances in the complete stage small-signal network rather than relying solely on a single Miller lump.
3. Estimate socket and wiring capacitance from the physical layout, then measure the assembled grid-node capacitance where practicable.
4. Re-run the complete RIAA response with actual tube-model capacitances and the measured/estimated layout parasitics.
5. Obtain explicit approval for any numerical RIAA error tolerance before declaring a pass.

No SPICE simulation, physical capacitance measurement, prototype test, requirements change or G2 gate closure is claimed.


## Arithmetic and notation correction — 2026-12-01

A review of the Miller arithmetic found that the previously entered 117.786 pF value was 0.400 pF too high. Recalculation gives 1.6 + 1.7 × (1 + 67.1094) = 117.386 pF. The corresponding 170 pF parasitic remainder is 52.614 pF. The lower Monte Carlo endpoint and derived results were corrected. The complete small-signal nodal calculation with the actual Q3 gm/rp, cathode bypass and JJ typical electrode capacitances gives approximately 117.403 pF at 1 kHz, consistent with the first-order estimate to about 0.017 pF. The equation notation in this note was also corrected to avoid malformed rendered math. No circuit or requirement changed.
