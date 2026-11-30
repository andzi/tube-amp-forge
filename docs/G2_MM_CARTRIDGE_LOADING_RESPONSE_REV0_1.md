# G2 — Ortofon 2M Red MM Cartridge Loading Response Screen

**Revision:** 0.1  
**Status:** Analytical source/load screen; proposal only  
**Gate:** G2 PHONO MM/MC  
**Recorded:** 2026-11-30T21:xx:xx+02:00 (Europe/Vilnius; exact commit time to be confirmed)  
**Calculation:** `analysis/phono/mm_cartridge_loading_response.py`

## 1. Objective and scope

Quantify the interaction between the representative Ortofon 2M Red moving-magnet cartridge's stated coil resistance/inductance, a nominal 47 kΩ resistive input load, and the total cartridge capacitance. This checks whether the existing MM input-capacitance budget is compatible with the cartridge's stated 150–300 pF total-load range.

Affected requirements: PH-002 and IN-002. The 47 kΩ / 150–300 pF values are the representative cartridge's published load conditions, not a universal requirement for every MM cartridge and not a newly approved project-wide input specification.

## 2. Inputs and evidence classification

| Input | Value | Classification |
|---|---:|---|
| Cartridge coil DC resistance | 1.3 kΩ | Ortofon published specification, as recorded in current G2 MM analysis |
| Cartridge inductance | 700 mH | Ortofon published specification, as recorded in current G2 MM analysis |
| Resistive load | 47 kΩ | Ortofon recommended load / project representative case |
| Total capacitance | 150–300 pF | Ortofon recommended total load |
| JJ E88CC Cgk | 3.1 pF | JJ datasheet typical |
| JJ E88CC Cga | 1.4 pF | JJ datasheet typical |
| E88CC stage voltage gain magnitude | 19.1 V/V | Existing Koren-model analytical candidate |
| Fixed input shunt capacitance | 50 pF | Existing candidate netlist assumption; not measured |

The original JJ E88CC datasheet is retained at `docs/datasheets/jj-electronic_e88cc.pdf`; the project transcription is `docs/datasheets/JJ_E88CC_6922_DATASHEET_TRANSCRIPTION.md`. The capacitance figures are typical values without published tolerance in the two-page source. The Ortofon coil values are treated as nominal lumped R-L parameters; frequency-dependent loss and cartridge mechanical/electromechanical behavior are not represented.

## 3. Input-capacitance budget

First-order Miller estimate:

\[
C_{M}=C_{gk}+C_{ga}(1+|A_v|)
\]

Using JJ typical capacitances and the existing candidate gain:

\[
C_M=3.1+1.4(1+19.1)=31.24\;\mathrm{pF}
\]

Adding the netlist's 50 pF fixed shunt allowance:

\[
C_{preamp,JJtyp}=31.24+50=81.24\;\mathrm{pF}
\]

The third-party Koren model capacitances (3.7 pF and 2.3 pF) give:

\[
C_{M,Koren}=3.7+2.3(1+19.1)=49.93\;\mathrm{pF}
\]

\[
C_{preamp,Koren}=49.93+50=99.93\;\mathrm{pF}
\]

These are two estimates, not guaranteed bounds. The JJ values are typical, the Koren model is not validated, and the 50 pF fixed allowance is an unmeasured design assumption.

To achieve 150–300 pF total cartridge capacitance, the implied external tonearm/interconnect capacitance is:

| Preamp estimate | External capacitance for 150 pF total | External capacitance for 300 pF total |
|---|---:|---:|
| JJ-typical estimate, 81.24 pF | 68.76 pF | 218.76 pF |
| Koren estimate, 99.93 pF | 50.07 pF | 200.07 pF |

Therefore, the present candidate is plausibly compatible with the representative cartridge's total-load range, provided the actual cable/arm capacitance is known and the assembled preamplifier input capacitance is measured. It is not evidence that a 100 pF maximum is met.

## 4. Cartridge R-L-C response calculation

The analytical source model is a Thevenin voltage source in series with:

- \(R_s=1.3\;\mathrm{k\Omega}\)
- \(L_s=0.700\;\mathrm{H}\)

The load is:

\[
Z_L(f)=\left(\frac{1}{47\;\mathrm{k\Omega}}+j2\pi f C_T\right)^{-1}
\]

and the source-to-load transfer is:

\[
H(f)=\frac{Z_L(f)}{R_s+j2\pi fL_s+Z_L(f)}
\]

The response is normalized to its own 1 kHz value for each capacitance. The calculation script sweeps 20 Hz–20 kHz with 100,001 logarithmically spaced points. The undamped LC frequency \(1/(2\pi\sqrt{LC})\) is reported only as a reference; the loaded peak is determined from the complete complex divider.

| Total capacitance | Unloaded LC frequency | Loaded peak vs 1 kHz | Peak frequency | 20 kHz vs 1 kHz |
|---:|---:|---:|---:|---:|
| 150 pF | 15.532 kHz | +0.002 dB* | 20 Hz* | −5.774 dB |
| 200 pF | 13.451 kHz | +0.172 dB | 6.128 kHz | −6.785 dB |
| 250 pF | 12.031 kHz | +0.568 dB | 7.278 kHz | −8.025 dB |
| 300 pF | 10.983 kHz | +0.995 dB | 7.541 kHz | −9.301 dB |

*At 150 pF the calculated response is monotonically decreasing over the 20 Hz–20 kHz sweep; the reported +0.002 dB at 20 Hz is the numerical maximum, not a resonance peak.

Independent check: the undamped resonance values follow directly from \(f_0=1/(2\pi\sqrt{LC})\). For example, at 200 pF, \(f_0=13.451\;\mathrm{kHz}\), matching the script output. The loaded peak is lower because the 47 kΩ load and 1.3 kΩ series resistance damp the network.

## 5. Interpretation and design consequences

1. A single fixed input capacitor cannot be assumed optimal for every MM cartridge. The total load includes preamplifier input, tonearm wiring and interconnect cable.
2. For the representative 2M Red, the 150–300 pF total range produces materially different upper-audio-band cartridge responses in this lumped model: approximately −5.77 to −9.30 dB at 20 kHz relative to 1 kHz. This is cartridge loading behavior, not an error in the RIAA network.
3. The 47 kΩ load must be evaluated with the intended cartridge population. Other MM cartridges can have substantially different inductance and recommended capacitance.
4. A selectable low-parasitic input capacitor bank is a reasonable proposal, but exact values and switching implementation should follow measured cable/arm capacitance and the intended cartridge set. No switch or value is approved here.
5. The RIAA network itself must continue to be assessed separately against the approved 3180/318/75 µs equalization. Do not tune the RIAA network to cancel an assumed cartridge resonance.

## 6. Limitations and next calculations

- The source model is a linear series R-L approximation; it omits frequency-dependent winding resistance, distributed capacitance, mechanical resonance, stylus/generator response and record-cutting characteristics.
- The calculation does not include tube input nonlinearity, input coupling capacitor tolerances, relay/contact capacitance or physical layout.
- The Ortofon 5.5 mV output rating's exact measurement termination is not reinterpreted here. Consequently, this loading transfer is normalized to 1 kHz and is not used to revise the existing absolute gain budget.
- No SPICE simulation, physical measurement or prototype test was performed.
- Next: define the intended MM cartridge compatibility envelope, measure/declare cable capacitance, then calculate switched input-capacitor values and tolerance/parasitic sensitivity. Follow with complete RIAA-plus-cartridge response and overload/noise work.

## 7. Reproducibility

Run:

```bash
python3 analysis/phono/mm_cartridge_loading_response.py
```

The script uses only the Python standard library. The table above is generated by its complex-impedance model. This document and script are analytical artifacts; neither constitutes a circuit approval or G2 gate closure.
