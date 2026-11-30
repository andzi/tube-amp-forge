# G2 — PHONO B+ Branch RC Isolation Screen

**Revision:** 0.1  
**Recorded:** 2026-11-30T23:10:12+02:00 (Europe/Vilnius)  
**Status:** Conditional first-order supply calculation; proposal only  
**Gate:** G2 PHONO / G5 PSU — OPEN

## 1. Objective

Quantify the DC and ideal ripple consequences of a shared raw B+ source feeding separate filtered 250 V and 180 V PHONO branches. This screens the required dedicated filtered phono branch without choosing between a shared rectifier and a dedicated phono transformer/rectifier.

## 2. Existing candidate load

The current MM operating-point report gives the following nominal stereo DC loads:
- 180 V E88CC cathode-follower rail: 24.014 mA.
- 250 V E88CC/ECC83S gain-stage rail: 8.676 mA.
- Total phono DC load: 32.690 mA.

These are Koren-model candidate currents, not tolerance maxima or guaranteed production loads. The E88CC model has a material mismatch against the JJ typical point; use these currents only for preliminary sizing.

## 3. Conditional DC dropper calculation

If, and only if, the 180 V follower rail is derived from a 250 V common raw B+ source using a series resistor:

\[
R_{drop}=\frac{250-180}{24.014\ \mathrm{mA}}
=2.915\ \mathrm{k\Omega}
\]

\[
P_{drop}=I^2R=1.681\ \mathrm{W}
\]

The follower rail consumes:

\[
P_{180}=180(24.014\ \mathrm{mA})=4.323\ \mathrm{W}
\]

The dropper input power is:

\[
P_{in,180}=250(24.014\ \mathrm{mA})=6.004\ \mathrm{W}
\]

Thus 1.681 W is dissipated in the series dropper alone. If implemented as two equal RC sections, each resistor is approximately 1.457 kΩ and dissipates approximately 0.840 W at nominal load. These are nominal calculations; resistor pulse rating, temperature rise, ventilation and fault behavior are not checked.

The rail is poorly regulated by a simple resistor. For the 2.915 kΩ total resistance, current variation produces:

| 180 V branch current variation | Approximate DC rail shift |
|---:|---:|
| ±10% | ∓7.0 V |
| ±20% | ∓14.0 V |

These are sensitivity examples, not assumed tube-current tolerances. Raw B+ regulation adds directly to the rail variation. A resistor dropper alone therefore does not establish a stable 180 V operating rail across mains, tube and load variation.

## 4. Idealized RC ripple attenuation

For a single unloaded first-order RC section:

\[
|H(j\omega)|=\frac{1}{\sqrt{1+(\omega RC)^2}}
\]

A two-section cascade is screened as the product of the two section magnitudes. This assumes a low source impedance and negligible incremental loading of the intermediate and final filter nodes. Actual tube-stage supply sensitivity, capacitor ESR/ESL, wiring and common return impedance are not included.

### 4.1 Candidate 180 V branch

For a nominal 70 V drop, use two equal sections for calculation only:
- \(R_1=R_2=1.457\ \mathrm{k\Omega}\)
- \(C_1=C_2=470\ \mu\mathrm{F}\)
- Total series resistance: 2.915 kΩ.
- Total nominal DC drop: 70.0 V.
- Total nominal resistor dissipation: 1.681 W.

Ideal attenuation:

| Ripple frequency | One section | Two-section cascade |
|---:|---:|---:|
| 50 Hz | −46.66 dB | −93.31 dB |
| 100 Hz | −52.68 dB | −105.36 dB |
| 120 Hz | −54.26 dB | −108.52 dB |

The large ideal attenuation is not evidence that the actual supply will achieve these values. The 180 V rail regulation, dynamic stage current, source impedance, physical layout and common-mode coupling must be included in the full model.

### 4.2 Candidate 250 V gain-stage branch

For a separate two-section branch, an illustrative filter is:
- \(R_1=R_2=220\ \Omega\)
- \(C_1=C_2=470\ \mu\mathrm{F}\)
- Nominal branch current: 8.676 mA.
- Total DC drop: 3.82 V.
- Total resistor dissipation: 33 mW.
- The raw source would need to be approximately 253.82 V to deliver 250 V after this nominal drop.

Ideal attenuation:

| Ripple frequency | One section | Two-section cascade |
|---:|---:|---:|
| 50 Hz | −30.20 dB | −60.40 dB |
| 100 Hz | −36.21 dB | −72.42 dB |
| 120 Hz | −37.97 dB | −75.94 dB |

The 250 V branch's raw input voltage is not specified; the 253.82 V figure is a conditional DC requirement for this illustrative filter, not a selected B+ rail.

## 5. Stored energy and safety

A 470 µF capacitor stores approximately:
- 7.61 J at 180 V.
- 14.69 J at 250 V.

Two filter capacitors per rail increase stored energy further. Capacitor voltage ratings must be based on maximum no-load/high-mains voltage and fault conditions, not nominal rail voltage. Bleeder resistors do not prove capacitors are discharged. Any energized measurement or servicing requires a competent person, appropriately rated equipment, safe discharge procedure and voltage verification. Protective earth must remain bonded.

No creepage/clearance value is specified here; those must be determined from the applicable standards and actual construction conditions.

## 6. Shared versus dedicated phono supply

### Option A — shared rectifier, separate filtered phono branches

The calculations show that a two-section RC branch can theoretically provide strong 100/120 Hz attenuation. The 180 V rail can be derived from a 250 V raw source only with a large nominal drop and substantial resistor dissipation; regulation is poor without additional regulation or a separate winding. The 250 V gain branch needs its own isolation/filtering and raw-source headroom.

Advantages: one rectifier and transformer, fewer magnetic sources, lower cost and simpler heater/rectifier count. Disadvantages: shared transformer/rectifier source impedance and return paths remain common; actual ripple coupling must be modelled and measured.

### Option B — dedicated phono transformer/rectifier

A dedicated winding/transformer and rectifier can establish the 180 V and 250 V domains independently and reduce shared source impedance. It does not automatically guarantee lower ripple or hum; the transformer, rectifier, reservoir, filters, physical placement and return paths still require design. Additional magnetic components can increase pickup if poorly located.

The present calculation does not establish that either option meets a phono noise/hum target because no PHONO supply-ripple acceptance limit or measured stage supply sensitivity has been approved.

## 7. Engineering disposition

**Classification:** calculation / conditional assumption / proposal.  
**Status:** no supply architecture, transformer, rectifier, resistor, capacitor or B+ value approved.

The simple 250 V-to-180 V resistor dropper is not recommended as a final regulated rail on its own because it dissipates approximately 1.68 W and has large current sensitivity. Carry a separate 180 V winding or a properly regulated 180 V branch as alternatives for detailed G5 analysis. Retain the required separately filtered phono branch regardless of whether the upstream rectifier/transformer is shared or dedicated.

## 8. Remaining work

1. Obtain the actual B+ transformer secondary voltage, winding resistance/regulation, rectifier topology, reservoir capacitance and source impedance.
2. Calculate loaded/no-load/high-mains/low-mains B+ and ripple with the selected rectifier's actual datasheet operating conditions.
3. Model each tube stage's B+ ripple-to-output transfer at 50/60 Hz and 100/120 Hz, including the complete complex chain and channel coupling.
4. Include capacitor ESR/ESL, resistor tolerance, tube-current spread, startup charging and single-fault conditions.
5. Compare the shared filtered branch with a dedicated transformer/rectifier using identical load, ripple and hum acceptance conditions.
6. Verify physical hum/magnetic coupling in the final chassis only under a qualified measurement plan.

No SPICE simulation, transformer sizing, rectifier selection, physical measurement, safety review or G2/G5 gate closure is claimed.

## 9. Sources

- Existing PHONO candidate rail currents and operating points: docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md.
- Existing shared-versus-dedicated rectifier comparison: docs/G5_B_PLUS_RECTIFIER_COMPARISON.md.
- Existing heater-domain and safety analysis: docs/G5_HEATER_SUPPLY_ANALYSIS.md.
