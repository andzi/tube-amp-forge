# G2 — ECC99 Q3 Loading, Q4 Grid-Return and Full-Chain Gain Correction

**Revision:** 0.1  
**Recorded:** 2026-12-01 (Europe/Vilnius)  
**Status:** Analytical loading/noise trade-off; no resistor value approved  
**Gate:** G2 PHONO / G5 auxiliary power — OPEN

## 1. Objective

Correct the ECC99 Q4 full-chain calculation for the proposed grid-return resistor. The earlier full-chain screen used Q3 gain calculated with a 1 MΩ AC load, while the ECC99 candidate proposed a 200 kΩ Q4 grid-return resistor connected to Q3 through a 22 µF coupling capacitor. This omitted Q3 loading and overstated the Q4 grid drive and full-chain gain.

This report also corrects the Q4 grid-return resistor noise calculation by including the finite Q3 source impedance.

## 2. Inputs and evidence classification

**Project candidate values / prior analytical results:**
- Q3 ECC83S plate resistor: Ra3 = 180 kΩ.
- Q3 incremental plate resistance at candidate point: rp3 = 68.7 kΩ.
- Q3 cathode bypass: 470 µF; at 200 Hz its reactance is approximately 1.69 Ω, so the Q3 source resistance is approximated by Ra3 || rp3 for this screen.
- Q3-to-Q4 coupling capacitor: 22 µF.
- Q4 grid reference: +80 V.
- ECC99 Q4 candidate: two sections in parallel, Vgk,Q = −7.5 V, Rk common = 34.954 kΩ, 22 Ω per-section ballast.
- ECC99 Q4 small-signal gain at 1 kHz into 100 kΩ: 0.938843 V/V, from the exploratory Koren model.
- Previous Q3 gain with a 1 MΩ AC load: 67.1094 V/V.
- Previous ECC83S Q4 gain in the 41.412 dB integrated gain baseline: 0.97310 V/V.
- Previous 5× Quintet Red / LL1941 1:16 Q4-grid signal: 4.600624 V RMS, calculated using the 1 MΩ Q3 load assumption.
- 2M Red reference: 5.5 mV RMS at 1 kHz.
- Provisional line-stage gain: +10 dB.

The ECC99 nonlinear Koren model is not validated around this operating region. The 5× cartridge-output multiplier remains an engineering stress assumption, not an approved requirement.

## 3. Q3 source impedance and load effect

Q3 small-signal source resistance:

\[
R_{s3}=R_{a3}\parallel r_{p3}
=180\,k\Omega\parallel68.7\,k\Omega
=49.723\,k\Omega
\]

The old Q3 effective AC load with 1 MΩ grid return was:

\[
R_{L,old}=180\,k\Omega\parallel68.7\,k\Omega\parallel1\,M\Omega
=47.367\,k\Omega
\]

With a 200 kΩ Q4 grid return:

\[
R_{L,new}=180\,k\Omega\parallel68.7\,k\Omega\parallel200\,k\Omega
=39.822\,k\Omega
\]

Assuming Q3 transconductance is unchanged, its gain scales with this effective plate load:

\[
A_{v3,new}=67.1094\frac{39.822}{47.367}=56.4196\;V/V
\]

This is a −1.507 dB change. The 22 µF coupling capacitor has only 7.23 Ω reactance at 1 kHz, negligible against the hundreds-of-kΩ DC return and 49.7 kΩ source resistance for this 1 kHz screen.

## 4. Corrected Q4 drive and headroom

For the 5× Quintet Red / LL1941 1:16 case, the corrected Q4 grid drive with 200 kΩ is:

\[
V_{g4}=4.600624\frac{56.4196}{67.1094}
=3.86780\;V_{RMS}
\]

The earlier estimate added the full grid signal to the quiescent Vgk while holding the cathode fixed. That is invalid for a cathode follower. The corrected phase solver evaluates the instantaneous section cathode voltage, including the 22 Ω ballast drop, and calculates Vgk(t)=Vg(t)−Vk(t).

For the 200 kΩ case at 3.86780 V RMS grid drive, the 8192-phase nonlinear Koren solution gives instantaneous Vgk from −7.836 to −7.171 V. At the leading 470 kΩ candidate, 4.367345 V RMS drive gives −7.880 to −7.129 V. The Q4 cathode tracks the grid, so the actual Vgk excursion is a small fraction of the full grid signal.

Q2 is also a cathode follower: using Av=0.952305 and 0.72655 V RMS grid drive, its first-order Vgk peak is −1.597 V, not −0.619 V. Q3, the bypassed common-cathode stage, is closer to the Vgk=0 marker at approximately −0.952 V peak for the 5× 1:16 case.

For 1:32 at the 470 kΩ candidate, the corrected Q4 grid drive is 7.8773 V RMS and the nonlinear Koren solution gives instantaneous Vgk from −8.194 to −6.838 V. The corrected Q2 estimate is −1.558 V and Q3 estimate −0.874 V. The previous claim that 1:32 crosses the Q2/Q4 positive-grid boundary is withdrawn. This does not establish full-band overload capability or approve 1:32.

## 5. Grid-return resistor trade-off

The following values are calculated for alternative grid-return resistors. The Q3 load and gain are recalculated for each value. Q4 peak Vgk uses the same 5× Quintet Red / LL1941 1:16 source case. System output assumes the resulting MM phono gain and provisional +10 dB line gain.

| Q4 grid return | Q3 gain | Q4 grid drive | Q4 maximum instantaneous Vgk | System output | Line gain for 2.00 V | Q4 grid-return resistor noise, output-referred | Coupling time constant |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 200 kΩ | 56.420 V/V | 3.868 V RMS | −7.171 V | 1.660 V RMS | 11.620 dB | 1.497 µV RMS | 5.49 s |
| 330 kΩ | 61.222 V/V | 4.197 V RMS | −7.144 V | 1.801 V RMS | 10.910 dB | 1.264 µV RMS | 8.35 s |
| 470 kΩ | 63.707 V/V | 4.367 V RMS | −7.129 V | 1.874 V RMS | 10.565 dB | 1.102 µV RMS | 11.43 s |
| 1 MΩ | 67.109 V/V | 4.601 V RMS | −7.110 V | 1.974 V RMS | 10.113 dB | 0.796 µV RMS | 23.09 s |

Noise method:
- Q3 source resistance = 49.723 kΩ, in series with the 22 µF coupling capacitor.
- Q4 grid-return resistor represented by its Norton current-noise PSD, 4kT/Rgrid.
- Grid-node impedance includes Rgrid, Q3 source path and Cgrid in parallel.
- Output noise is integrated through the frequency-dependent ECC99 follower gain over 200 Hz–20 kHz at 293.15 K.
- This is only the Q4 grid-return resistor contribution; Q3 tube/resistor noise, the +80 V reference noise, ECC99 tube noise and other sources are excluded.

The actual grid-node capacitance is approximately 5.455 pF using JJ typical Cgk/Cga and the ECC99 follower gain. With Q3 source resistance in parallel with Rgrid, the loaded pole is approximately 733 kHz for 200 kΩ and remains above 600 kHz for all options. The added 20 kHz pole attenuation is below 0.005 dB. The earlier claim that 200 kΩ was needed to control the ECC99 input-capacitance pole is therefore not supported once the actual Q3 source impedance is included.

The coupling-capacitor time constant is approximated by (Rgrid + Rs3) × 22 µF. This is a startup/settling consideration, not an audio-band high-pass corner.

## 6. Corrected integrated MM gain

The previous 41.412 dB integrated MM gain used the 1 MΩ Q3 load and ECC83S Q4. Replacing Q3 load and Q4 gain with the ECC99 candidate gives:

\[
G_{new}=41.412
+20\log_{10}\left(\frac{A_{v3,new}}{67.1094}\right)
+20\log_{10}\left(\frac{0.938843}{0.97310}\right)
\]

For the 200 kΩ option, this is 39.594 dB, giving:
- 2M Red phono output: 0.5249 V RMS.
- System output with +10 dB line gain: 1.6598 V RMS.
- Line gain required to produce 2.00 V RMS system output: 11.620 dB.

For 470 kΩ, the corresponding candidate system output at +10 dB line gain is approximately 1.874 V RMS, requiring approximately +10.565 dB line gain for 2.00 V RMS.

For 1 MΩ, the system output is approximately 1.974 V RMS at +10 dB line gain, requiring +10.113 dB for 2.00 V RMS.

The +10 dB line-stage gain is provisional, not a confirmed final gain. The 2.00 V figure is the project reference level; the calculations do not approve a new line-stage gain or phono circuit.

## 7. Engineering disposition

**The original 200 kΩ rationale is withdrawn.** It was based on an isolated grid-return RC calculation and did not account for Q3 loading. It costs approximately 1.51 dB of Q3 gain compared with 1 MΩ, while its loaded input-capacitance pole is not materially better in the complete source network.

Carry **470 kΩ as the leading provisional analysis candidate**, not an approved value:
- Corrected 8192-phase Q4 result at 470 kΩ: instantaneous Vgk maximum −7.129 V; Q2 first-order maximum −1.597 V; Q3 first-order maximum approximately −0.952 V. The bypassed Q3 gain stage is the closest to the approximate Vgk=0 marker.
- It recovers approximately 0.565 dB versus the 200 kΩ option.
- Its grid-return resistor contribution is approximately 1.10 µV RMS, output-referred.
- Its coupling-capacitor time constant is shorter than the 1 MΩ option.

Keep 330 kΩ and 1 MΩ as comparison alternatives. The 1 MΩ option maximizes gain and minimizes the grid-return resistor noise contribution, but has the longest coupling-capacitor startup time constant and the least Q4 headroom margin among the options. The 200 kΩ option offers the shortest settling time and most Q4 margin but has the worst gain/noise trade-off.

JJ's current ECC99 datasheet does not specify a maximum grid-circuit resistance. No option can be called manufacturer-compliant on that parameter until a controlled manufacturer limit or justified engineering basis is obtained. Startup sequencing, capacitor charging, grid-reference fault behavior, grid current and mute timing must be checked before selecting a value.

## 8. Reproducibility and limitations

Calculation script: analysis/phono/ecc99_q3_loading_full_chain_correction.py.

This is a small-signal loading/gain calculation plus a linear thermal-noise integration and reuse of the existing Koren-based Q4 follower model. It is not a full nonlinear four-stage simulation, LTspice run, measurement, validated tube-noise prediction, tube-spread analysis or safety review. No resistor, line gain, operating point or topology is approved. G2 remains OPEN.


## 9. Nonlinear Q4 follow-on at the 470 kΩ candidate drive

Using the corrected 8192-phase quasi-static Koren calculation at 4.367345 V RMS Q4 grid drive (the 470 kΩ full-chain case):
- Q4 output: 4.10014 V RMS.
- Per-section current range: 1.13940–1.36327 mA.
- H2–H10 THD: 0.041981%.
- Output peak: −5.794 V to +5.803 V around the quiescent node.

This was independently recalculated with the corrected node-dependent inner current-root bracket. It remains a quasi-static, unvalidated Koren-model result; grid current, clipping recovery, tube variation and parasitic transient behavior are not represented. No LTspice simulation or physical measurement was performed.


## 10. Conditional MM/MC reference output levels at 470 kΩ

Using the conditional 40.6487 dB phono gain for the 470 kΩ grid-return option and the provisional +10 dB line gain:

| Source reference | Cartridge/SUT output | Phono output | System output |
|---|---:|---:|---:|
| Ortofon 2M Red MM | 5.500 mV RMS | 0.5927 V RMS | 1.874 V RMS |
| Denon DL-103 / LL1941 1:16 | 3.899 mV RMS | 0.4201 V RMS | 1.329 V RMS |
| Ortofon Quintet Red / LL1941 1:16 | 7.610 mV RMS | 0.8200 V RMS | 2.593 V RMS |
| Ortofon Quintet Red / LL1941 1:32 | 13.726 mV RMS | 1.4790 V RMS | 4.677 V RMS |

These are linear reference-level extrapolations, not overload or maximum-output results. The 5× stress screen is separate. The 1:16 ratio remains the more conservative MC gain option among these two SUT ratios; the 1:32 output may impose greater downstream line-stage headroom demands.


**Reference-source assumption:** The +80 V Q4 grid-bias reference is treated as an AC ground for this loading/noise calculation, matching the ideal VREF source in the candidate netlist. The physical reference supply's output impedance, decoupling and noise are not yet designed; these must be included in the final noise, transient and fault analysis.


## 11. Sources and linked project records

- JJ Electronic, ECC99 manufacturer datasheet (official PDF): https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc99.pdf
- JJ Electronic, E88CC manufacturer datasheet (official PDF): https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf
- Project operating-point and gain basis: docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md.
- Original ECC99 standalone follower screen: docs/G2_ECC99_PARALLEL_PHONO_FOLLOWER_CANDIDATE_SCREEN_REV0_1.md.
- Corrected 1 kHz headroom screen: docs/G2_ECC99_PHONO_FULL_CHAIN_1KHZ_HEADROOM_SCREEN_REV0_1.md.
