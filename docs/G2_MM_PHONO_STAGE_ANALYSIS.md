# G2 MM Phono Stage — Preliminary Topology and Gain Analysis

**Revision:** 0.9  
**Updated:** 2026-11-30T22:29:22+02:00 (Europe/Vilnius)  
**Status:** Engineering proposal; no circuit values or tube types approved  
**Gate:** G2 phono (preliminary analysis)  
**Date:** 2026-11-29T22:46:54+02:00 (initial Git commit)

## 1. Objective and affected requirements

Develop a practical MM phono-stage architecture with accurate RIAA replay equalization and enough gain/headroom to feed the common volume and line stage.

Relevant requirements: PH-001, PH-002, PH-005, IN-002, SYS-001/002, EMC-001, PSU-001/002 and PERF-011/012. MM loading and the exact phono-stage output level remain open; the proposed 47 kΩ // 100 pF load is not approved.

## 2. Confirmed inputs and assumptions

### Confirmed
- MM phono input is required.
- RIAA replay equalization shall use the three approved time constants: 3180 µs, 318 µs and 75 µs.
- Main analog audio path is tube-based.
- A separate filtered phono B+ branch is required.
- MM input loading and RIAA implementation details remain engineering work.

### Provisional comparison case
- Ortofon 2M Red: 5.5 mV output at 1 kHz, 5 cm/s; 1.3 kΩ DC coil resistance; 700 mH internal inductance; recommended load 47 kΩ and total load capacitance 150–300 pF.
- Provisional line-stage gain: 10 dB net, leading candidate only.
- Reference system output: 2.00 V RMS (used for S/N reference, not a mandated nominal output).
- Provisional MM load for analysis: 47 kΩ in parallel with 100 pF. The total capacitance must include arm wiring, interconnect cable and input circuitry; 100 pF at the preamp connector is not the total cartridge load. For the 2M Red example, the remaining tonearm/cable capacitance would need to contribute approximately 50–200 pF to reach Ortofon's 150–300 pF recommendation. This must be measured/declared for the intended cable/arm population.

## 3. RIAA transfer function

For the three approved time constants, the normalized playback response is proportional to:

\[
H(s)=\frac{1+s\tau_2}{(1+s\tau_1)(1+s\tau_3)}
\]

where:
- \(\tau_1=3180\,\mu s\)
- \(\tau_2=318\,\mu s\)
- \(\tau_3=75\,\mu s\)

The final implementation must normalize the response at 1 kHz and verify the full complex transfer function, not just the three nominal RC products. Loading, source impedance, tube-stage gain/impedance, component tolerances and parasitic capacitances all alter the realized response.

The 7950 µs low-frequency playback pole appearing in some later disc-reproduction specifications is not added here; PH-001 explicitly confirms the three-time-constant RIAA characteristic. Any additional subsonic/warp filter would be a separate proposal and must not silently alter PH-001.

## 4. Gain requirement from the representative MM cartridge

At 2.00 V RMS system output and 10 dB net line gain, the phono stage must deliver:

\[
V_{phono}=\frac{2.00}{10^{10/20}}=0.6325\,V_{RMS}
\]

For the 5.5 mV Ortofon 2M Red reference output:

\[
G_{MM}=20\log_{10}(0.6325/0.0055)=41.2\,dB
\]

Thus, approximately **41.2 dB net phono gain at 1 kHz** is the starting reference for this cartridge and the provisional 10 dB line-stage gain.

### Integrated gain candidate

The preliminary operating-point calculation in `docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md` gives:

| Block | 1 kHz gain |
|---|---:|
| E88CC input common-cathode stage | +25.62 dB |
| E88CC interstage cathode follower into N1 network | −0.42 dB |
| Buffered N1 RIAA network, loaded-node-to-grid | −20.080 dB |
| ECC83S post-RIAA common-cathode stage | +36.54 dB |
| ECC83S final cathode follower into 100 kΩ | −0.24 dB |
| **Net MM phono gain** | **+41.41 dB** |

At 5.5 mV RMS this predicts approximately 0.647 V RMS at the phono output, 1.91 V RMS at the RCA connector and 2.05 V RMS differential at the XLR connector using the current line/output-stage gain candidates. This is a small-signal gain budget, not an overload or THD result.

### Input-capacitance constraint

A high-gain ECC83S common-cathode input stage at approximately 35 dB gain would have a first-order Miller input capacitance around 141 pF before socket/wiring capacitance. That is incompatible with a 100 pF preamplifier input-capacitance target.

The leading candidate therefore moves the first gain stage to an E88CC at approximately 25.6 dB gain. Using the source Koren model's 3.7 pF grid-cathode and 2.3 pF grid-plate capacitances gives approximately 50 pF Miller input capacitance. This leaves roughly 50 pF for internal wiring/socket/connector capacitance if the preamplifier input is to remain at or below 100 pF. External tonearm/interconnect capacitance is additional and must be considered against the selected cartridge's total-load recommendation.

For a 5 V RMS system output, the same assumptions require 1.581 V RMS at the phono output, or approximately 49.2 dB net gain from 5.5 mV. This is 8 dB above the 2 V reference case. Groove-velocity overload margin must be checked separately.

## 5. Candidate tube architecture

### Leading candidate: E88CC input gain + E88CC RIAA driver + ECC83S post-RIAA gain/output buffer

Per channel:
1. JJ E88CC first triode, common-cathode MM input gain stage.
2. JJ E88CC second triode, cathode follower driving the low-impedance full three-time-constant passive N1 RIAA network.
3. JJ ECC83S first triode, post-RIAA common-cathode gain stage.
4. JJ ECC83S second triode, final phono cathode follower to the line-level source selector.

This uses one E88CC and one ECC83S per channel. The E88CC input stage is preferred over an ECC83S input stage because its lower gain reduces Miller capacitance while retaining adequate aggregate gain. The E88CC follower provides the low source impedance required by the N1 network; the ECC83S follower provides a low-impedance phono output.

### Candidate operating points

The preliminary Koren-model operating-point set is documented in `docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md`:
- E88CC input stage: 250 V B+, 100 kΩ plate resistor, 1.5 kΩ unbypassed cathode resistor; approximately 1.63 mA, 25.6 dB gain and 50 pF Miller capacitance.
- E88CC RIAA driver: 180 V plate rail, 80 V grid reference, 6.8 kΩ cathode resistor; approximately 12.0 mA and 90 Ω small-signal output resistance.
- ECC83S post-RIAA gain: 250 V B+, 180 kΩ plate resistor, 1.5 kΩ cathode resistor with 470 µF bypass; approximately 36.5 dB gain.
- ECC83S final follower: 250 V plate, 80 V grid reference, 40.2 kΩ cathode resistor; approximately 2.0 mA and 500 Ω output resistance into 100 kΩ.

These are analytical model points, not selected values. The third-party E88CC Koren model has a material mismatch against the JJ typical plate-resistance point; validate its curves before relying on exact results.

### Preliminary tube count and heater arithmetic

- 2 × E88CC heaters: 0.60 A at 6.3 V.
- 2 × ECC83S heaters: 0.60 A at 6.3 V.
- Stereo MM-stage heater load: **1.20 A at 6.3 V**, or **7.56 VA** nominal.

The former 80 V heater-elevation candidate is invalid for the E88CC input triode: its nominal Vk−Vh would be −77.55 V, exceeding JJ's −60 V limit. Carry +40 V as the revised phono heater-elevation candidate, with the +80 V follower grid-bias reference kept electrically separate. The 40 V value is only a static candidate; cold-start, warm-up, shutdown, reference-loss and single-fault conditions remain to be checked.

## 6. RIAA network alternatives

### A. Low-impedance passive N1 network driven by an E88CC cathode follower — preferred

**Advantages**
- The RIAA network is driven from an approximately 90 Ω source, rather than directly from a high-impedance ECC83S plate.
- The E88CC's second triode is the dedicated RIAA driver; the first triode is the MM input gain stage.
- The ECC83S dual triode is used after the RIAA network for gain and final output buffering.
- The 10 Hz–50 kHz analytical response remains close to the ideal curve when the estimated 170 pF post-RIAA ECC83S grid capacitance is included.

**Disadvantages**
- Requires separate candidate 250 V and 180 V B+ domains.
- Requires a +40 V phono heater-elevation candidate and a separate +80 V DC grid-bias reference for the follower grids.
- Input capacitance is still model-dependent; verify the complete input connector, socket and wiring capacitance.
- Tube model and tube-to-tube variation remain unvalidated.

### B. Direct ECC83S plate drive into a re-synthesized N1 network

This remains a lower-current alternative, but its high source impedance makes response more sensitive to ECC83S source resistance and tube spread. Retain as a comparison, not the preferred design.

### C. Active feedback RIAA

Not the baseline candidate. It may be studied for comparison, but any change from the intended passive equalization architecture must be justified and must not violate the approved tube-based signal-path requirement.

## 7. Loading and input interface

The provisional 47 kΩ // 100 pF load is a common starting point, not an approved value. The total input capacitance is:

\[
C_{total}=C_{input}+C_{cable}+C_{tonearm}+C_{wiring}
\]

The MM input connector should be designed so that the selected cartridge sees a defined resistive and capacitive load. Any switchable capacitance should be implemented with short, low-parasitic wiring and a clearly documented total capacitance. A high-impedance input grid node must be protected against RF ingress and hum without adding excessive capacitance or noise.

## 8. Noise, overload and power-supply requirements

For the 2M Red's 1.3 kΩ DC coil resistance, the ideal resistor thermal-noise density at 293 K is approximately 4.59 nV/√Hz; integrated over a flat 20 kHz rectangular bandwidth this is approximately 0.649 µV RMS. The 5.5 mV reference output is therefore about 78.6 dB above this simplified source-resistance noise. This is only a baseline calculation: the actual cartridge impedance is inductive, the phono stage applies RIAA weighting, and the final noise bandwidth is not a flat 20 kHz rectangle. The first tube's input-referred noise and hum should be comfortably below the source-noise contribution, and must be calculated with the actual cartridge impedance model.

- First-stage input-referred noise is likely to dominate the MM stage; calculate resistor thermal noise and tube noise at the actual source impedance and bandwidth.
- Use the exact cartridge source resistance/inductance model for the chosen cartridge population. A 5.5 mV example alone does not define the lowest-output MM cartridge.
- Check peak groove-velocity overload at every stage, including the first tube, RIAA network, second tube and output buffer.
- Check subsonic warp/rumble response separately; do not silently add an extra high-pass pole to the approved RIAA response.
- Use a dedicated filtered phono B+ branch. Compare RC/CRC/LC filtering against the actual stage current and ripple sensitivity.
- Heater supply may be AC or DC, but the final choice must be based on measured/calculated hum, heater-to-cathode limits, grounding and heat. No heater method is selected.
- Keep the MM input physically away from mains transformer flux, rectifier charging loops, relay coils and Bluetooth/RF circuitry.

## 9. Preliminary recommendation

Proceed with the **E88CC common-cathode MM input stage, E88CC cathode-follower RIAA driver, low-impedance passive N1 network, ECC83S post-RIAA gain stage and ECC83S final cathode follower** as the leading architecture for detailed simulation. It addresses the input-capacitance problem of a high-gain ECC83S input stage while retaining the existing one-E88CC/one-ECC83S-per-channel tube count.

Do not freeze the tube types or circuit. The design must demonstrate:
- RIAA response and tolerance across the full frequency range with the actual post-RIAA tube input capacitance;
- total input capacitance at the MM connector and compatibility with cartridge/cable loading;
- input-referred noise and hum;
- maximum groove-signal overload margin;
- adequate output impedance and load drive;
- acceptable THD and headroom;
- heater-to-cathode compliance and B+ safety.

The detailed operating-point candidate is in `docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md`; the RIAA driver comparison and updated tolerance study are in `docs/G2_MM_INTERSTAGE_BUFFER_COMPARISON.md`.

## 10. Calculation and verification plan

1. Select the MM cartridge source-impedance envelope from manufacturer data.
2. Synthesize the split RIAA network with the selected tube-stage source/load impedances.
3. Calculate actual time constants and normalized response, including loading and parasitics.
4. Calculate gain at 1 kHz and across frequency; verify nominal gain for 2–7 mV cartridge scenarios once a cartridge range is adopted.
5. Calculate thermal noise, tube noise, hum coupling and input-referred noise.
6. Calculate overload for reference and peak groove velocities.
7. Calculate tube operating points, plate dissipation, grid/cathode/anode voltages and heater-to-cathode stress.
8. Simulate AC response, transient overload, noise (with model limitations), tolerance and power-supply ripple after model validation.
9. Measure RIAA response, noise, hum, overload and distortion on a safely constructed prototype.

The separate analytical RIAA-network calculations are documented in `docs/G2_MM_INTERSTAGE_BUFFER_COMPARISON.md`; no LTspice simulation, nonlinear tube simulation, physical measurement or safety review has been performed for this note.

## 11. Sources

- JJ Electronic ECC83S manufacturer datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc83s.pdf
- JJ Electronic E88CC manufacturer datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf
- Ortofon 2M Red official specifications: https://ortofon.com/products/2m-red
- John Broskie, “Phono Preamps at Last” (split passive RIAA insertion-loss discussion and tube-stage topology; the article notes its displayed designs were not tested in hardware or SPICE): https://www.tubecad.com/2007/09/blog0118.htm
- IEC 60098:2020 record/reproduction characteristic background: https://standards.iteh.ai/catalog/standards/clc/a07ea2e9-9f5d-4943-86c6-99764f103a6f/en-iec-60098-2020

**Evidence classification:** Tube and cartridge values are sourced manufacturer data. Gain and heater figures are analytical calculations. Topology and tube choices are proposals. No simulation or measurement is claimed.


## 8. Koren common-cathode operating-point correction — 2026-11-30T09:46:00+02:00

The common-cathode calculation helper was corrected to pass plate-to-cathode voltage into the Koren equation. The MM input and post-RIAA gain operating points are updated in `docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md` revision 0.2. The overall 1 kHz gain changes from +41.35 dB to +41.34 dB; the topology/gain-allocation conclusion is unchanged. These remain analytical model estimates, not measured tube results.


## 12. E88CC input-capacitance manufacturer-data correction — 2026-11-30T21:10:00+02:00

The earlier 49.9 pF Miller estimate used the third-party Koren model's Cgk=3.7 pF and Cga=2.3 pF. The JJ E88CC datasheet typical values are Cgk=3.1 pF and Cga=1.4 pF. At the candidate |Av|=19.1 V/V, the corresponding first-order Miller estimates are 31.24 pF (JJ typical data) and 49.93 pF (Koren parameters). With the candidate 50 pF fixed input shunt capacitance, total first-order estimates are 81.2 pF and 99.9 pF respectively.

The 99.9 pF estimate must not be described as the nominal manufacturer-data result. Neither estimate is a guaranteed maximum: the JJ datasheet values are typical without tolerances, and the third-party model capacitances are not validated. Actual tube, socket, relay, grid-stopper and layout capacitance must be budgeted and measured. The 100 pF preamplifier input-capacitance figure remains a proposal, not an approved PH-002 value.

The detailed calculation and correction history are recorded in `docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md` revision 0.3 and `docs/G2_LL1941_LOADED_MC_SUT_SCREEN_REV0_2.md` revision 0.2.


## 13. E88CC heater-cathode polarity correction — 2026-11-30T21:10:00+02:00

The earlier +80 V heater elevation was a rating violation for the E88CC input triode. JJ specifies a maximum cathode-negative-to-heater voltage of 60 V. With the candidate input cathode at 2.45 V and heater elevation at 80 V, Vk−Vh = −77.55 V, exceeding the limit by 17.55 V.

The revised working candidate is +40 V phono heater elevation, separate from the +80 V DC grid references used by the E88CC and ECC83S followers. At nominal operating points the four phono triode sections have Vk−Vh of −37.55 V, +41.65 V, −38.95 V and +40.76 V. A center-referenced 6.3 V RMS heater winding adds approximately ±4.45 V peak to each heater leg; the resulting static peak magnitudes remain below the respective JJ limits. This is not startup/shutdown or single-fault validation. See `docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md` revision 0.4 for the calculation and remaining checks.


## 14. Integrated gain correction — E88CC follower source impedance double-count

The earlier +41.34 dB integrated gain multiplied the E88CC follower's gain into the RIAA network load by a RIAA transfer that also included a 90 Ω source resistance. This double-counted the follower output resistance. The corrected transfer from the already-loaded follower output node to the ECC83S grid is −20.080 dB; the standalone network report's −20.152 dB remains valid for a 90 Ω Thevenin source reference, but must not be used after the loaded follower gain.

The corrected integrated gain is +41.412 dB (reported as +41.41 dB). At 5.5 mV RMS the analytical phono output is approximately 0.647 V RMS; with the provisional +10 dB line gain this is approximately 2.05 V RMS system output. This correction supersedes the earlier integrated gain and output figures; it does not change any approved requirement or approve a circuit.
