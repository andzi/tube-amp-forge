# G2 MM Phono Stage — Preliminary Topology and Gain Analysis

**Revision:** 0.4  
**Status:** Engineering proposal; no circuit values or tube types approved  
**Gate:** G2 phono (preliminary analysis)  
**Date:** 2026-11-29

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

Thus, **approximately 41.2 dB net phono gain at 1 kHz** is the starting reference for this cartridge and the provisional 10 dB line-stage gain. It is not a universal MM gain requirement.

### Passive-network gain recovery
The impedance-aware N1 passive RIAA candidate in `docs/G2_RIAA_NETWORK_SYNTHESIS.md` revision 0.2 has a calculated 20.504 dB insertion loss at 1 kHz for its stated ECC83S source and following-grid load assumptions. For this candidate, the two tube voltage-gain stages therefore need approximately **61.7 dB aggregate gain at 1 kHz** before the unity-gain output buffer: 41.2 dB net required + 20.50 dB network loss. A first-stage gain near 29.5 dB would leave about 32.2 dB for the second stage. These are candidate gain allocations, not selected operating points. The earlier 20.9 dB / 62.1 dB estimate remains a rough conventional split-network comparison and is superseded for the re-synthesized N1 candidate only.

The reference split arrangement places the 3180/318 µs shelving network between gain stages and the 75 µs low-pass section before the final buffer. It is attractive because the high-frequency pole can also reduce out-of-band noise before the output buffer. The exact component network must be synthesized with the real tube-stage source/load impedances and Miller capacitance.

For a 5 V RMS system output, the same assumptions require 1.581 V RMS at the phono output, or approximately 49.2 dB gain from 5.5 mV. This is 8 dB above the 2 V reference case. It does not by itself establish the required groove-velocity overload margin; the maximum cartridge output and record velocity envelope must be defined and checked separately.

## 5. Candidate tube architecture

### Leading candidate: two gain stages with split passive RIAA, followed by a tube buffer

Per channel:
1. High-input-impedance, low-noise tube voltage-gain stage.
2. An E88CC interstage cathode follower driving a low-impedance full three-time-constant passive N1 RIAA network.
3. A second ECC83S voltage-gain stage.
4. The second triode in the same E88CC envelope as the final phono output buffer.
3. Second tube voltage-gain stage.
4. Tube output buffer to isolate the phono network from the line-level source selector and common volume control.

A practical first candidate family for the two voltage-gain stages is JJ ECC83S / 12AX7. Its manufacturer datasheet gives a typical point of 250 V anode, −2 V grid, 1.2 mA anode current, 1.6 mA/V transconductance, 62.5 kΩ plate resistance and μ=100. These are typical datasheet conditions, not selected operating points. The relatively high plate resistance means that the RIAA network and following load must be designed around the actual source impedance; the tube cannot be assumed to be a low-impedance driver. A separate JJ E88CC / 6922 is the candidate final buffer, with one active section per channel or a parallel-section arrangement to be evaluated; its actual cathode-follower operating point must respect plate dissipation and heater-cathode limits.

A JJ E88CC / 6922 is a candidate for both the interstage RIAA driver and final phono buffer, using one triode for each function in the same tube per channel. The manufacturer gives a typical point of 90 V, −1.3 V, 15 mA, 12.5 mA/V and 2.6 kΩ, with a 6.3 V / 0.30 A heater. The preliminary 90 Ω source estimate assumes gm ≈ 11 mA/V at a proposed 12 mA operating current; it is not a datasheet guarantee. The proposed 180 V plate rail, approximately 81 V cathode, 79 V grid reference and 80 V heater reference are only a candidate bias arrangement. At 12 mA and 99 V plate-to-cathode, the estimated dissipation is 1.19 W per triode. The actual load line, grid bias, heater-cathode limits, startup behavior and output impedance must be verified.

### Preliminary tube count and heater arithmetic

If the topology uses one ECC83S and one E88CC per channel:
- 2 × ECC83S heaters: 2 × 0.30 A = 0.60 A at 6.3 V.
- 2 × E88CC heaters: 2 × 0.30 A = 0.60 A at 6.3 V. Both triode sections in each E88CC are used (one interstage driver and one final buffer).
- Preliminary stereo MM-stage heater load: **1.20 A at 6.3 V**, or **7.56 VA** nominal.

This is only a candidate MM-stage heater estimate. It excludes any active MC-specific gain tube(s), rectifier, 6E5 indicators, line/output tubes, control electronics and design margin. Heater-to-cathode voltage must be checked for the final buffer elevation/reference.

## 6. RIAA network alternatives

### A. Split passive RIAA between two tube gain stages — preferred starting point

**Advantages**
- Allows each RC section to be loaded and buffered by a known tube-stage impedance.
- Avoids requiring one very large passive network to perform all equalization at a single node.
- Provides a clear way to calculate and tune the three RIAA time constants.
- Can use stable film/C0G capacitors and precision resistors.

**Disadvantages**
- Realized time constants depend on the impedances of both tube stages and on the network topology.
- Component tolerance, tube spread and parasitic capacitance must be controlled.
- The second stage must provide enough gain and low enough output impedance to drive the selector/volume network, or a separate buffer is required.

### B. Single passive RIAA network between gain blocks

This is a possible alternative if the complete network can be designed for the selected source and load impedances. It may be simpler to analyze as one transfer function, but can impose a larger insertion loss and more demanding impedance conditions.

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

Proceed with a **two-stage ECC83S tube MM stage, an E88CC interstage cathode follower driving the low-impedance passive N1 RIAA network, and the second E88CC triode as the final phono buffer** as the leading architecture. The buffer comparison and tolerance study are in `docs/G2_MM_INTERSTAGE_BUFFER_COMPARISON.md`. Use ECC83S as the first voltage-gain candidate and E88CC as the buffer candidate for calculations only. The representative 2M Red case indicates about 41.2 dB net phono gain at 1 kHz when paired with a provisional 10 dB line stage to produce 2 V RMS system output.

Do not freeze the tube types or circuit. The design must first demonstrate:
- RIAA response and tolerance across the full frequency range;
- input-referred noise and hum;
- maximum groove-signal overload margin;
- adequate output impedance and load drive;
- acceptable THD and headroom;
- heater-to-cathode compliance and B+ safety.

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
