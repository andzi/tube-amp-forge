# G5 B+ Rectifier and Power-Domain Comparison

**Revision:** 0.4  
**Status:** Preliminary component screening; no rectifier or PSU topology approved  
**Gate:** G5 power supply (preliminary analysis)  
**Date:** 2026-11-29

## 1. Objective and affected requirements

Screen practical vacuum-tube rectifier candidates for the mandatory tube-rectified B+ supply, and compare a shared rectifier with separately filtered phono/line/output/indicator branches against dedicated phono rectification.

Affected requirements: PSU-001/002, PH-005, EMC-001, SAFE-001/002/003, IND-001 and SYS-002.

## 2. Confirmed requirements and open inputs

### Confirmed
- B+ shall use a vacuum-tube rectifier (PSU-001).
- A separate filtered phono supply branch is required (PH-005).
- Heater supply topology, rectifier type, B+ rail values and transformer size remain open.
- Two 6E5 indicators add 0.60 A at 6.3 V heater load and a material target-current load.
- The active audio tube complement and operating points are not yet selected.

### Important limitation

A rectifier cannot be selected by its headline maximum DC current alone. The transformer secondary voltage, capacitor/choke input topology, first reservoir capacitance, effective series resistance per anode, mains frequency, load current, startup, regulation and temperature all determine whether a datasheet operating point is valid.

## 3. Manufacturer rectifier candidates

The following data are from current JJ Electronic datasheets. The table shows representative capacitor-input operating points, not universal maximums.

| Rectifier | Heater | Capacitor-input operating examples | Main implications |
|---|---:|---|---|
| 5Y3S | 5 V, 2.0 A (10 VA) | 2×350 V AC, 20 µF, 50 Ω, 125 mA DC, 360 V DC; 2×500 V, 10 µF, 140 Ω, 84 mA, 560 V DC | Directly heated; relatively modest current; higher heater VA and significant voltage drop; data example uses smaller reservoir capacitance |
| EZ81 / 6CA4 | 6.3 V, 1.0 A (6.3 VA) | 2×250 V AC, 2×150 Ω, 50 µF, 160 mA DC, 245 V DC; 2×350 V, 2×230 Ω, 50 µF, 150 mA, 352 V DC; 2×450 V, 2×310 Ω, 50 µF, 100 mA, 497 V DC | Indirectly heated; useful current capability for a preamp; 6.3 V heater rail; first-cap limit 50 µF |
| GZ34S / 5AR4 | 5 V, 1.9 A (9.5 VA) | 2×300 V AC, 2×75 Ω, 60 µF, 250 mA DC, 330 V DC; 2×400 V, 2×125 Ω, 60 µF, 250 mA, 430 V DC; 2×500 V, 2×175 Ω, 60 µF, 200 mA, 560 V DC | Indirectly heated; high current capacity; 5 V heater winding; 60 µF maximum reservoir capacitor in datasheet |
 
The JJ datasheets also show choke-input examples:
- 5Y3S: 10 H at 2×350 V gives 150 mA DC and 245 V DC.
- EZ81: 10 H at 2×250/350/450 V gives 180/180/150 mA DC and 199/288/378 V DC.
- GZ34S: 10 H at 2×300/400/500/550 V gives 250/250/250/225 mA DC and 250/330/420/465 V DC.

These are operating examples with specific transformer and filter conditions. Do not interpolate them into a design without the manufacturer's full rating charts and the actual circuit.

## 4. Preliminary comparison

### 5Y3S

**Advantages**
- Lower DC output current can be suitable for a genuinely low-current preamplifier.
- Directly heated rectifier.
- May provide a lower B+ under appropriate transformer/filter conditions.

**Disadvantages**
- The 5 V / 2 A heater consumes 10 VA.
- The JJ capacitor-input examples are limited to 125 mA at 2×350 V / 20 µF and 84 mA at 2×500 V / 10 µF.
- Directly heated construction means startup and B+ rise behavior must be assessed carefully.
- Not a leading choice until total B+ load and B+ voltage are known.

### EZ81 / 6CA4

**Advantages**
- 6.3 V / 1 A heater, which may simplify the heater transformer arrangement.
- JJ specifies 150–160 mA DC in capacitor-input examples with a 50 µF reservoir and 150–230 Ω effective resistance per anode.
- Indirectly heated, which can provide a useful B+ warm-up delay.
- Datasheet example at 2×250 V AC produces 245 V DC at 160 mA, close to a plausible preamplifier B+ rail.

**Disadvantages**
- 50 µF maximum reservoir capacitance; the actual first capacitor and effective resistance must obey the datasheet.
- The heater adds 1 A to the 6.3 V heater winding.
- It may be insufficient if the final tube complement/output stages demand more than its valid operating envelope.

**Preliminary status:** Leading candidate for detailed sizing if the eventual total B+ load and transformer conditions fit the JJ datasheet.

### GZ34S / 5AR4

**Advantages**
- Higher current capability, with 250 mA capacitor-input examples at 2×300/400 V AC.
- Indirectly heated.
- 60 µF maximum reservoir capacitor in the JJ datasheet.
- More headroom for a higher-current tube complement.

**Disadvantages**
- Requires a separate 5 V / 1.9 A heater winding (9.5 VA).
- Can be unnecessarily large for a modest-current preamplifier.
- Higher secondary voltage and lower rectifier drop can result in excessive B+ if the transformer is not designed for the actual load.
- Its startup and no-load B+ behavior still require analysis.

**Preliminary status:** Keep as the higher-current alternative if the final audio/output tube complement pushes the EZ81 outside its valid design envelope.

## 5. B+ power-domain architecture

### Option A — One tube rectifier, separate downstream filtered branches

One mandatory tube rectifier feeds a main reservoir/filter network. Separate downstream branches feed:
- phono stages (low-noise, dedicated filtering);
- line and tone stages;
- RCA output stage;
- XLR output stage;
- 6E5 target/plate supplies;
- any auxiliary tube circuits.

**Advantages**
- One rectifier and one HV secondary.
- Lower cost, size and heater burden.
- Separate RC/LC filtering and star/branch returns can reduce coupling without multiple rectifiers.

**Disadvantages**
- All branches share transformer and rectifier source impedance.
- Current transients from output stages can modulate the common reservoir.
- The phono branch needs adequate rejection and return-path isolation.

### Option B — Dedicated phono transformer and tube rectifier

A separate transformer/rectifier supplies the phono stages, while the main tube rectifier supplies the rest of the preamplifier.

**Advantages**
- Stronger supply-domain separation and reduced shared impedance between phono and high-current stages.
- Phono B+ can be optimized independently for voltage, ripple and startup.
- May improve hum/noise margin in a very sensitive MC/MM input.

**Disadvantages**
- Additional transformer, rectifier tube, heater winding, reservoir/filter components, cost, size and magnetic field sources.
- More complex PE/chassis/grounding and single-fault analysis.
- A separate transformer can worsen magnetic coupling if placed poorly.
- The benefit must be demonstrated by noise/hum analysis and measurement, not assumed.

### Preliminary recommendation

Start with **one tube rectifier and independently filtered/decoupled downstream branches**, including a dedicated phono branch and a separately decoupled indicator branch. Evaluate a separate phono transformer/rectifier only if calculated ripple rejection, shared-source impedance or measured hum/noise cannot meet the phono target with the shared source.

This is an engineering starting point, not an approved PSU decision.

## 6. 6E5 indicator load integration

The dual 6E5 heater load is 0.60 A at 6.3 V (3.78 VA). The target-current data vary by RCA revision:
- 1944 RCA sheet: 0.8 mA at 125 V and 2 mA at 250 V.
- RCA RC-17 (1954): 3 mA at 200 V and 4 mA at 250 V.
- Earlier RCA/Cunningham data: approximately 4.5 mA per tube at 100/200/250 V.

Use 4.5 mA per tube as the preliminary conservative typical planning value until the actual 6E5 manufacturer/revision is selected. At 250 V, the two targets plus triode plate currents require approximately 9.38–9.48 mA total, about 2.35–2.37 W DC. This is not a guaranteed maximum. The actual target voltage, current, plate resistor dissipation and heater-cathode limit must be checked against the selected tube datasheet.

## 7. Transformer and filter sizing method

The transformer must be selected only after the actual circuit load is known. Required steps:
1. Sum B+ current by stage at the chosen operating points, including both 6E5 targets and triode plates.
2. Select the rectifier and input-filter topology.
3. Choose transformer secondary RMS voltage to achieve the required loaded B+ after rectifier drop and filter losses.
4. Calculate the effective series resistance per anode, including transformer winding resistance and any external resistor, against the rectifier datasheet.
5. Check reservoir capacitance against the rectifier maximum and calculate charging-pulse current, transformer RMS current and capacitor ripple current.
6. Calculate B+ ripple and branch attenuation at 100/120 Hz and harmonics, using the actual mains frequency.
7. Check no-load/high-mains B+, low-mains/maximum-load B+, regulation, warm-up, startup overshoot and discharge behavior.
8. Size transformer VA using actual winding RMS currents and temperature-rise ratings. Do not equate DC load current to secondary RMS current.
9. Check rectifier heater winding and all audio-tube/6E5 heater windings, including heater voltage under load and startup.
10. Check fusing, inrush, thermal behavior, stored energy, bleeders and fault cases.

## 8. Safety and reliability

- B+ can be lethal and capacitors can retain dangerous energy after power-off. A bleeder resistor is not proof of discharge.
- Require a qualified person, appropriately rated instruments, a defined discharge procedure and voltage verification before any service.
- Rectifier tube/socket, transformer secondary, reservoir capacitor and filter components must be rated for worst-case no-load and fault voltages.
- The rectifier must not be operated outside the manufacturer's reservoir-capacitance, peak-current, PIV, series-resistance or thermal limits.
- Protective earth must be bonded to chassis; never disconnect PE to cure hum.
- Single-fault analysis must include open/shorted filter capacitors, rectifier arcing, failed bleeder, failed series resistor, heater-to-cathode fault and transformer insulation failure.

## 9. Preliminary recommendation and unresolved decisions

- If the 6E5 target rail is supplied by a passive branch and the final XLR driver current is near the lower end of its 5–13 mA/triode envelope, the **JJ EZ81** may remain a lower-heater-burden candidate, but it is not the conservative choice.
- Carry the **JJ GZ34S** as the leading rectifier candidate for the revised 139–179 mA base B+ load. If the optional 0D3/VR150 branch is adopted, a preliminary 6 kΩ series-resistor scenario raises the total B+ load to approximately 145–203 mA; this is only a screening estimate and must be recalculated with the final 6E5 load and branch conditions.
- Keep both candidates open until the actual transformer, first capacitor, effective series resistance, B+ envelope and complete tube operating points are calculated.
- Do not select the 5Y3S unless a lower-current, higher-drop supply is justified by the final B+ operating point.
- Use one tube rectifier initially, with separate filtered phono, line/output and 6E5 branches. A dedicated phono transformer/rectifier remains an alternative to be decided after ripple/noise calculations.
- Do not select transformer VA, secondary voltage, first capacitor or choke until the complete tube complement and operating points are established.

## 10. Sources

- JJ Electronic 5Y3S datasheet: https://www.jj-electronic.com/images/stories/product/rectifying_tubes/pdf/5y3s.pdf
- JJ Electronic EZ81 datasheet: https://www.jj-electronic.com/images/stories/product/rectifying_tubes/pdf/ez81.pdf
- JJ Electronic GZ34S datasheet: https://www.jj-electronic.com/images/stories/product/rectifying_tubes/pdf/gz34s.pdf
- JJ Electronic rectifier product family: https://www.jj-electronic.com/en/rectifying-tubes
- RCA 6E5 sheet, 1944: https://rtellason.com/tubedata/6E5.PDF
- RCA Receiving Tube Manual RC-17 (1954): https://www.scribd.com/document/1036578977/RCA-Receiving-Tube-Manual-RC-17-1954

**Evidence classification:** Rectifier and indicator values are from manufacturer datasheets/manuals. Comparisons are engineering judgment. No complete power budget, transformer selection, SPICE simulation, physical measurement or qualified safety review is claimed.


## 11. Interaction with the optional 0D3 / VR150 indicator regulator

The Tung-Sol 0D3/VR150 data specify a 150 V nominal operating voltage, a 5–40 mA continuous operating-current range, a minimum 185 V DC anode supply to ensure starting, and 2 V regulation over 5–30 mA (4 V over 5–40 mA). These are source datasheet values; the selected manufacturer's revision must be confirmed before a final design.

For an illustrative upstream B+ range of 240–350 V and a **6.0 kΩ** series resistor, the total current in the indicator regulator branch is:

\[
I_{branch}=\frac{V_{B+}-150\,V}{6.0\,k\Omega}
\]

- At 240 V: 15.0 mA; series-resistor dissipation 1.35 W.
- At 350 V: 33.3 mA; series-resistor dissipation 6.67 W.

These are total branch currents, not 0D3 tube currents. The 0D3 current is (I_{0D3}=I_{branch}-I_{6E5,150V}). The actual 6E5 target and plate current at a 150 V rail must be obtained from the selected 6E5 data and indicator circuit. As a conservative check, even subtracting the older 9.4 mA 6E5 planning load leaves approximately 5.6–23.9 mA through the regulator, within the 0D3 5–40 mA continuous range. The true load at 150 V is expected to differ and must be calculated rather than assumed.

The base B+ current estimate of 139–179 mA already includes the earlier 6E5 load planning allowance. For a screening estimate, replace that allowance with the 15.0–33.3 mA regulator-branch current, giving approximately **145–203 mA** total B+ current. This is not a transformer rating and does not include startup or tolerance margins. The 6.0 kΩ resistor must be implemented as a voltage-rated, thermally derated resistor string; a nominal 15 W aggregate rating is only a preliminary class, not a final selection. The 0D3's own dissipation, ventilation, socket and fault behavior require review.

The 0D3 minimum 185 V starting-supply condition is met by the assumed 240–350 V upstream range only if the supply remains above that value during startup and worst-case loading. Confirm the full cold-start and low-mains condition. If the 0D3 is removed or fails open, the indicator rail must not expose the 6E5s or adjacent circuitry to an unsafe/excessive voltage; consider the tube's internal pin-3/pin-7 safety link and the actual socket wiring.

This is a conditional architecture dependency, not an approved regulator choice. The actual B+ envelope, 6E5 load at 150 V, series resistor and startup/fault behavior must be settled together.
