# G1 XLR Output-Stage Quantitative Comparison — Preliminary

**Revision:** 0.2  
**Recorded:** 2026-11-30T08:42:20+02:00 (Europe/Vilnius)  
**Status:** Analytical comparison; both architectures remain proposals  
**Gate:** G1 OPEN  
**Authority:** `docs/FINAL_REQUIREMENTS.md` revision 0.5 and approved decisions  
**Evidence class:** Analytical winding-ratio and load arithmetic, manufacturer datasheet data, and first-order tube small-signal estimates. No SPICE simulation, physical measurement, transformer characterization, or safety review is claimed.

## 1. Objective and affected requirements

Quantitatively advance the two retained true-balanced XLR candidates:
- ECC88 push-pull driver with Lundahl LL1970 transformer.
- Active ECC88 differential voltage stage with two ECC88 cathode-follower output legs.

Affected requirements: SYS-002, OUT-002, OUT-003, OUT-004, OUT-006, OUT-007, OUT-009, OUT-010, PERF-001 through PERF-007, PERF-013 through PERF-015, PSU-001/002, SAFE-001 through SAFE-004 and EMC-001.

This note does not approve an XLR architecture and does not resolve the approved PERF-007 output-impedance definition. It does not interpret 10 kΩ as a confirmed minimum operating load; 10 kΩ is the stated performance-test load.

## 2. Confirmed requirements and open definitions

### Confirmed
- XLR must be true-balanced, with both legs carrying equal-amplitude, opposite-phase signals.
- Output voltage is measured differentially between pins 2 and 3.
- At least 5 V RMS differential at 1 kHz into 10 kΩ, at no more than 0.1% THD.
- Output-stage active audio devices must be vacuum tubes.
- Global negative feedback is permitted but not mandatory.
- RCA and XLR operation is selectable; simultaneous operation is not required.
- PERF-007 is no more than 150 Ω from 20 Hz to 20 kHz.

### Open
- Whether PERF-007 is per-leg or differential for XLR.
- Whether 10 kΩ is the minimum normal operating load.
- Common-mode load, output impedance measurement convention, CMRR, amplitude/phase mismatch, cable capacitance and cable length.
- Exact tube operating points, B+ rails, feedback topology, muting and output DC-fault protection.

Do not silently treat 150 Ω as a per-leg or differential limit.

## 3. LL1970 manufacturer winding interpretation

The Lundahl LL1970 datasheet identifies two 5.5-ratio primary windings, two 1-ratio secondary windings and one 0.5-ratio tertiary feedback winding. The manufacturer's ECC88 push-pull application connects the two 1-ratio output windings in series for the balanced output, with the 0.5-ratio winding used for feedback.

Source: Lundahl, *Tube Line Output Transformer LL1970*, datasheet revision R240315 PL, https://www.lundahltransformers.com/wp-content/uploads/datasheets/1970.pdf

### 3.1 Differential turns ratio

For series-connected primary halves and series-connected output halves:

\[
N_P:N_{OUT}=(5.5+5.5):(1+1)=11:2=5.5:1
\]

Therefore, neglecting winding loss:

\[
V_P=5.5V_{OUT,diff}
\]

| Differential output | Ideal primary differential voltage |
|---:|---:|
| 0.5 V RMS | 2.75 V RMS |
| 1.0 V RMS | 5.50 V RMS |
| 2.0 V RMS | 11.0 V RMS |
| 5.0 V RMS | 27.5 V RMS |

For a purely differential 10 kΩ load, the ideal reflected primary load is:

\[
R_P=10,000(5.5)^2=302.5\,k\Omega
\]

Under symmetrical push-pull operation, each primary half corresponds to approximately 151.25 kΩ in the half-circuit. This ideal reflection excludes leakage inductance, magnetizing inductance, winding capacitance, copper loss and the actual tube source impedances.

The two 18 Ω secondary windings contribute approximately 36 Ω in series. A simple resistive estimate at 10 kΩ gives:

\[
20\log_{10}\left(\frac{10,000}{10,036}\right)=-0.0312\,dB
\]

This is only the copper-resistance contribution, not the transformer insertion loss over frequency.

### 3.2 Tertiary feedback winding ratio

The tertiary winding has a 0.5 ratio relative to one 5.5 primary half. The balanced output uses two 1-ratio secondary windings in series. Thus the ideal tertiary-to-differential-output ratio is:

\[
\frac{N_{FB}}{N_{OUT,diff}}=\frac{0.5}{2}=0.25
\]

\[
\boxed{V_{FB}=0.25V_{OUT,diff}}
\]

| Differential output | Ideal tertiary voltage |
|---:|---:|
| 0.5 V RMS | 0.125 V RMS |
| 1.0 V RMS | 0.250 V RMS |
| 2.0 V RMS | 0.500 V RMS |
| 5.0 V RMS | 1.250 V RMS |

This ratio follows from the manufacturer winding ratios and series connection. The actual feedback signal depends on the specified winding polarity, load, winding resistance and external feedback network. The datasheet's application drawing must be followed for polarity; a polarity error can create positive feedback.

### 3.3 First-order output impedance and feedback screen

The existing G4 screening estimate uses JJ E88CC typical values \(r_p\approx2.6\,k\Omega\), primary-half DCR 660 Ω, secondary-half DCR 18 Ω and half-winding ratio 5.5:

\[
Z_{leg,OL}\approx\frac{2,600+660}{5.5^2}+18
=125.8\,\Omega
\]

\[
Z_{diff,OL}\approx2(125.8)=251.6\,\Omega
\]

For a hypothetical 150 Ω **differential** limit and the scalar feedback approximation:

\[
Z_{diff,CL}=\frac{Z_{diff,OL}}{1+T}
\]

\[
T\geq\frac{251.6}{150}-1=0.677
\]

This is a screening requirement on loop-gain magnitude, not a feedback-resistor calculation. It does not establish loop stability, frequency response, THD or the actual loaded output impedance.

The ideal tertiary voltage ratio is 0.25. Only in a simplified unity-summing interpretation would this be used as \(\beta=0.25\), giving a forward-gain screening value \(A\geq0.677/0.25=2.71\). The real Lundahl mixed-feedback connection must be modeled from the complete schematic and its actual resistor network; this simplified result must not be used to select components.

### 3.4 Core-flux screening limitation

The LL1970 datasheet specifies 90 V RMS primary before saturation at 50 Hz. The Lundahl line-output product table labels the same 90 V figure at 30 Hz, creating a manufacturer-source discrepancy. The 50 Hz value gives a provisional V/f screen only:

\[
V_{P,max}(f)\approx90\frac{f}{50}
\]

This gives 36 V RMS at 20 Hz and 18 V RMS at 10 Hz. At the 1 V RMS differential frequency-response test level, the ideal primary signal is 5.5 V RMS. This is below the extrapolated 20 Hz and 10 Hz values, but does not prove the required distortion or frequency response. Obtain written clarification from Lundahl and use a validated transformer model or physical characterization before claiming low-frequency performance.

## 4. Active ECC88 differential candidate

### 4.1 Proposed topology for comparison

Per channel:
1. One ECC88 dual triode as a differential voltage stage, one triode per phase.
2. One ECC88 dual triode as two cathode-follower output legs, one per XLR pin.
3. Symmetrical coupling, bias and output networks.

This is a topology candidate only. No tail-current source, plate loads, cathode references, coupling capacitors, grid stoppers, output protection or operating point has been selected.

### 4.2 Differential-load half-circuit

For an ideal symmetrical differential output with a 10 kΩ load connected between pins 2 and 3, odd-mode half-circuit analysis gives an effective 5 kΩ load per leg to the virtual AC symmetry plane. This is a mathematical half-circuit result; it is not permission to replace the actual differential load with two 5 kΩ resistors to chassis in the full circuit.

At 5 V RMS differential:

\[
V_{leg}=2.5\,V_{RMS}
\]

\[
I_{leg}=\frac{2.5}{5,000}=0.500\,mA_{RMS}
\]

\[
I_{leg,pk}=0.707\,mA
\]

\[
V_{leg,pk}=2.5\sqrt{2}=3.536\,V
\]

The follower must therefore provide at least this linear AC swing at its output under the acceptance condition, plus margin for component tolerances, tube variation and the actual output network.

### 4.3 First-order follower output impedance

Using JJ E88CC typical transconductance \(g_m=12.5\,mS\):

\[
Z_{leg,OL}\approx\frac{1}{g_m}=80\,\Omega
\]

For two symmetrical legs:

\[
Z_{diff,OL}\approx160\,\Omega
\]

This is a small-signal first-order estimate. Actual impedance depends on operating current, cathode load, source impedance, feedback, tube spread, frequency, output coupling network and wiring.

For a hypothetical 150 Ω differential limit:

\[
T\geq\frac{160}{150}-1=0.0667
\]

If PERF-007 is defined per leg, the nominal 80 Ω estimate is below 150 Ω. If defined differentially, the nominal 160 Ω estimate is above 150 Ω before feedback. The approved XLR impedance definition remains open.

### 4.4 Heater comparison

The candidate uses four E88CC tubes for stereo:

\[
I_H=4(0.30)=1.20\,A\quad @\ 6.3\,V
\]

\[
P_H=7.56\,VA
\]

The two-E88CC LL1970 candidate has a nominal stereo heater load of 0.60 A / 3.78 VA. The active candidate therefore adds 0.60 A and 3.78 VA of nominal heater load. This comparison excludes any other tube allocation and does not establish the final transformer winding rating.

## 5. Side-by-side screening

| Characteristic | Active ECC88 | ECC88 + LL1970 |
|---|---:|---:|
| True-balanced output | Yes, if both legs are symmetrical and actively driven | Yes, balanced secondary |
| Nominal differential open-loop impedance estimate | 160 Ω | 251.6 Ω |
| Nominal per-leg estimate | 80 Ω | 125.8 Ω |
| Feedback screen for hypothetical 150 Ω differential limit | 0.067 | 0.677 |
| Stereo XLR-driver heater load | 7.56 VA | 3.78 VA |
| Output galvanic isolation | No | Yes |
| Transformer core limitation | None | Present |
| CMRR and balance evidence | Not yet calculated | Not yet calculated |
| THD / noise evidence | Not yet calculated | Not yet calculated |
| 10 Hz–50 kHz response evidence | Not yet calculated | Not yet calculated |

The two impedance estimates are not equivalent validated measurements. They are first-order screens from different simplified models and should not be used as a final ranking.

## 6. Engineering judgment and unresolved work

The active ECC88 architecture is promising because it avoids transformer core, leakage-inductance and winding-capacitance limitations. It costs an additional 3.78 VA of nominal heater power in this candidate and provides no galvanic output isolation.

The LL1970 offers a purpose-designed push-pull tube output transformer and galvanic isolation. Its tertiary feedback winding is useful, but feedback stability and low-frequency distortion remain unproven. The datasheet's 30/50 Hz saturation-label discrepancy requires manufacturer clarification.

Neither candidate can be selected until the following are complete:
1. Full per-triode DC operating points and plate dissipation.
2. Grid-drive and output-swing headroom at 5 V RMS differential.
3. Full differential and per-leg output impedance versus frequency.
4. XLR amplitude, phase, common-mode and CMRR calculations.
5. THD at the approved 20 Hz, 1 kHz and 20 kHz test conditions.
6. Noise, crosstalk and output-mode isolation.
7. Load and cable-capacitance stability.
8. Feedback loop gain, phase margin, startup, clipping recovery and tube spread.
9. Output DC fault, mute relay and single-fault analysis.
10. Heater-to-cathode voltage, B+ power, thermal and insulation review.

## 7. Safety

B+ and mains remain potentially lethal. This note is not construction or live-probing guidance. A competent person, appropriately rated equipment, safe discharge procedure and voltage verification are required for any later hardware work. Bleeder resistors do not prove capacitors are discharged. Protective earth must remain bonded. Transformer isolation ratings are not product-safety certification or a working-voltage approval.

## 8. Sources

- JJ Electronic, E88CC manufacturer datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf
- Lundahl Transformers, LL1970 manufacturer datasheet, revision R240315 PL: https://www.lundahltransformers.com/wp-content/uploads/datasheets/1970.pdf
- Lundahl Transformers, line-output transformer application information: https://www.lundahltransformers.com/line-output/

**Verification status:** Analytical arithmetic checked. No SPICE simulation, physical measurement, transformer characterization, qualified safety review or gate approval is claimed.


## 9. LL1970 low-frequency core-voltage and complete winding-DCR refinement — 2026-11-30T10:43:04+02:00

This section refines the earlier first-order screens using the current Lundahl LL1970 datasheet, revision R240315 PL. The datasheet states 90 V RMS maximum input with the primary windings in series at 50 Hz, corresponding to 16 V RMS output. It specifies 660 Ω per primary winding and 18 Ω per secondary winding.

### 9.1 Constant-V/f screening

For the 5.5:1 differential turns ratio:

\[
V_{P}=5.5V_{OUT,diff}
\]

Using the 90 V RMS / 50 Hz rating as a first-order constant-flux reference:

\[
V_{P,max}(f)\approx90\frac{f}{50}
\]

| Frequency | Extrapolated primary limit | Equivalent differential output |
|---:|---:|---:|
| 10 Hz | 18 V RMS | 3.27 V RMS |
| 20 Hz | 36 V RMS | 6.55 V RMS |

At the PERF-001 1 V RMS output test level, primary voltage is 5.5 V RMS. The arithmetic voltage margins are 10.3 dB at 10 Hz and 16.3 dB at 20 Hz. At 5 V RMS differential output, primary voltage is 27.5 V RMS: below the 20 Hz extrapolation by 2.34 dB, but above the 10 Hz extrapolation. PERF-005 specifies 5 V RMS at 1 kHz, not at 10 Hz; no 5 V / 10 Hz requirement is inferred.

This is only a constant-V/f core-flux screen. It does not predict THD, magnetizing inductance, phase response, saturation knee, core-loss heating or production variation. The manufacturer's rating and its test conditions govern; the linear frequency extrapolation is an engineering approximation.

### 9.2 Complete winding copper resistance referred to the output

With both primary halves and both secondary windings in series:

\[
R_{P,total}=2(660)=1320\;\Omega
\]

Referred to the differential secondary using the 5.5:1 turns ratio:

\[
R_{P,sec}=\frac{1320}{5.5^2}=43.64\;\Omega
\]

The two secondary windings contribute:

\[
R_{S,total}=2(18)=36\;\Omega
\]

Therefore the idealized total winding copper resistance referred to the differential output is:

\[
R_{Cu,diff}=43.64+36=79.64\;\Omega
\]

Into 10 kΩ, considering winding resistance alone:

\[
20\log_{10}\left(\frac{10000}{10000+79.64}\right)=-0.0688\;\mathrm{dB}
\]

This is more complete than the earlier secondary-only estimate of −0.0312 dB. It still excludes the tube's anode resistance, leakage inductance, magnetizing inductance, interwinding capacitance, feedback winding loading and frequency-dependent losses. The earlier 251.6 Ω differential open-loop estimate already included the tube's typical 2.6 kΩ anode resistance and should not be confused with the 79.64 Ω winding-only result.

### 9.3 Engineering disposition

The LL1970 candidate has comfortable first-order core-voltage margin at the 1 V RMS low-frequency response test level, but the extrapolation does not prove PERF-001. Full low-frequency response and THD still require a transformer model with traceable parameters or physical characterization. The winding-only copper loss is modest into 10 kΩ; it does not resolve the output-impedance requirement or feedback design.

**Verification:** arithmetic independently checked. No transformer simulation, impedance measurement, frequency-response measurement, THD measurement, hardware work or topology approval was performed. G1 remains OPEN.
