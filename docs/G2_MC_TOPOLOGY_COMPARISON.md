# G2 MC Input — SUT versus Active Tube Gain

**Revision:** 0.7  
**Updated:** 2026-11-30T22:29:22+02:00 (Europe/Vilnius)  
**Status:** Engineering comparison; proposal only  
**Gate:** G2 phono (preliminary analysis)  
**Date:** 2026-11-29T22:46:21+02:00 (initial Git commit)

## 1. Objective and affected requirements

Compare a moving-coil step-up transformer (SUT) feeding a tube MM/RIAA stage against a direct active low-noise tube MC stage. Relevant requirements: PH-001 through PH-005, IN-003, SYS-002, PSU-005/EMC-001 (as applicable), and the approved line gain range PERF-011. This note does not approve the proposed MC loading range or select a transformer/tube.

## 2. Confirmed inputs and provisional cases

### Confirmed
- An MC phono input is required.
- The primary analog audio path is tube-based; auxiliary semiconductors are permitted.
- RIAA time constants are 3180 µs, 318 µs and 75 µs.
- MC topology must compare SUT and active low-noise gain.
- Exact MC load and gain are not approved.

### Manufacturer cartridge examples
- Ortofon MC Quintet Red: 0.5 mV output at 1 kHz, 5 cm/s; internal DC resistance 7 Ω; recommended load >20 Ω.
- Denon DL-103: 0.3 mV at 1 kHz, 50 mm/s (5 cm/s); electrical impedance 40 Ω; manufacturer manual recommends at least 100 Ω when not using a transformer.
- These examples demonstrate that the MC input must accommodate substantially different source impedances and output voltages. They are representative cases, not a complete cartridge population.

### Provisional loading assumptions for calculation
- 47 kΩ secondary load, based on the proposed MM input load. This is not yet approved.
- Ideal transformer turns ratios are used for first-order calculations; winding resistance, leakage inductance, magnetizing inductance, capacitance and core effects are treated separately.
- 10 dB net line gain is used only as the leading gain-budget candidate from G1, not as an approved value.

## 3. SUT loading and gain calculations

For ideal turns ratio \(n=N_s/N_p\), the load reflected to the cartridge is:

\[
R_{primary}=\frac{R_{secondary}}{n^2}
\]

With a provisional 47 kΩ secondary load:

| SUT ratio | Ideal cartridge-side load |
|---:|---:|
| 1:8 | 734 Ω |
| 1:16 | 183.6 Ω |
| 1:24 | 81.6 Ω |
| 1:32 | 45.9 Ω |

A 1:16 setting gives the Denon DL-103 a nominal 183.6 Ω load, above Denon's stated ≥100 Ω recommendation. A 1:32 setting gives the Ortofon Quintet Red a nominal 45.9 Ω load, above Ortofon's >20 Ω recommendation. This is a promising first-order match for those two examples, subject to the actual transformer's winding and loading behavior.

Using the current candidate shared MM/RIAA stage's **41.41 dB net phono gain** and the provisional +10 dB line-stage gain, the idealized output levels are:

| Cartridge | SUT ratio | Ideal SUT output | Phono output | System output |
|---|---:|---:|---:|---:|
| Denon DL-103, 0.3 mV | 1:16 | 4.8 mV | 0.565 V | 1.786 V |
| Denon DL-103, 0.3 mV | 1:32 | 9.6 mV | 1.129 V | 3.572 V |
| Ortofon Quintet Red, 0.5 mV | 1:16 | 8.0 mV | 0.941 V | 2.976 V |
| Ortofon Quintet Red, 0.5 mV | 1:32 | 16.0 mV | 1.882 V | 5.953 V |

These are ideal-ratio/small-signal estimates and omit transformer insertion loss, winding resistance, loading and overload. The 2.00 V RMS value is an S/N reference, not a mandatory nominal output; the Denon 1:16 result being below 2 V is not itself a requirement failure. The 1:32 Denon case is unsuitable with the fixed 47 kΩ secondary load because its reflected load is only approximately 46.5 Ω; this fixed-load result does not rule out 1:32 with a corrected selectable secondary load. The 1:32 Ortofon case produces a high level and must pass overload/headroom checks; volume attenuation cannot protect stages located before the volume control.

For comparison, the required **net phono gain** without a SUT is approximately 66.5 dB for the 0.3 mV Denon and 62.0 dB for the 0.5 mV Ortofon, assuming 2 V system output and 10 dB line gain. With the preferred buffered N1 RIAA network, approximately 20.15 dB additional active gain is required to recover its calculated 1 kHz insertion loss. Thus the active tube gain blocks would need roughly 86.7 dB (Denon) or 82.2 dB (Ortofon) aggregate gain at 1 kHz if no SUT is used. A dedicated active MC head amplifier can provide part of this gain before the shared MM/RIAA section, but it must be evaluated for input-referred noise, overload and stability. The SUT provides approximately 24.1 dB at 1:16 or 30.1 dB at 1:32 passively, reducing the active gain burden by the same amount. Including the buffered N1 network's 20.15 dB insertion loss, the active tube stages need approximately 62.6 dB for Denon at 1:16, 58.2 dB for Ortofon at 1:16, or 52.2 dB for Ortofon at 1:32. The 1:32 Denon load is only 45.9 Ω with the fixed 47 kΩ secondary load and is below Denon's stated ≥100 Ω recommendation. Corrected complete-MM-interface E96 networks (116 kΩ for the 100 Ω target and 1.24 MΩ for the 500 Ω target, with 47 kΩ removed) meet the nominal 1 kHz loading target; 1:16 remains the preferred ratio pending source-impedance, loaded-response, noise and overload validation.

These values are reference-level calculations only. They do not include RIAA gain variation, record velocity peaks, cartridge output tolerances, transformer insertion loss, loading losses or overload headroom.

## 4. SUT candidate evidence

### Lundahl LL1941

The manufacturer's datasheet identifies the LL1941 as an MC input transformer for low-output MC cartridges:
- Amorphous cobalt core and dual-coil structure.
- Turns ratio options: 1:16 (series/series) and 1:32 (parallel/series).
- Primary winding DC resistance: 0.8 Ω per winding.
- Secondary winding DC resistance: 105 Ω per winding.
- Published response: 10 Hz–100 kHz ±1.0 dB for serial 1:16 only, measured with a 10 Ω source and open/unloaded secondaries; the datasheet gives no corresponding 1:32 response condition.
- Isolation between windings / windings and core: 3 kV / 1.5 kV.

The two ratios align with the initial Ortofon 7 Ω and Denon 40 Ω comparison cases when used with a 47 kΩ secondary load. The manufacturer's frequency-response condition is not the final circuit condition; the actual cartridge, selected ratio, MM input load, wiring capacitance and RIAA stage must be included. ±1 dB published response does not itself demonstrate a phono RIAA accuracy target.

### Lundahl LL1678

The LL1678 offers 1:8, 1:16 and 1:32 termination alternatives and is specified for MC pickup use. The manufacturer publishes winding resistances and loading combinations, and explicitly notes that the primary side requires a ground reference in MC applications. Its published frequency-response and distortion conditions differ by winding/termination and output connection. It is a useful flexible alternative, but the LL1941 is the cleaner first candidate for the two cartridge cases above.

### Manufacturer ratio guidance

Lundahl recommends selecting SUT ratio according to cartridge output impedance, with higher ratios for low-impedance cartridges and lower ratios for higher-impedance cartridges. Its published ranges include approximately 24–32 for 1–10 Ω cartridges and 8–24 for 10–40 Ω cartridges. This guidance supports comparing 1:32 for the 7 Ω Ortofon and 1:16 for the 40 Ω Denon; it does not replace checking the manufacturer's transformer-specific termination table.

## 5. Option A — SUT followed by the E88CC/ECC83S tube MM/RIAA stage

### Advantages
- Passive voltage step-up reduces the amount of active gain needed at the most noise-sensitive input.
- A low-noise transformer can present a more manageable signal level to a tube MM stage.
- A 1:16/1:32 ratio choice can cover the cited 40 Ω and 7 Ω cartridge examples.
- Keeps all active audio amplification tube-based.
- The current shared MM/RIAA candidate uses an E88CC input gain stage, E88CC RIAA follower and ECC83S post-RIAA gain/output buffer; SUT-fed MC can use this same stage with the selected transformer ratio.

### Disadvantages and risks
- Transformer cost and physical size; magnetic shielding and placement away from power transformers/rectifier loops are critical.
- Winding resistance, leakage inductance, interwinding capacitance and core behavior affect frequency response and noise.
- Reflected load changes with turns ratio and secondary loading; a fixed 47 kΩ MM input does not guarantee correct loading for every cartridge.
- Ground reference and shielding must be deliberately designed to avoid hum loops.
- Ratio switching adds relay/contact parasitics and switching transients.
- Transformer noise and magnetic pickup need physical verification; ideal transformer simulation is insufficient.

## 6. Option B — Direct active low-noise tube MC stage

### Advantages
- No MC SUT core or winding parasitics.
- Input loading can be selected directly at the cartridge connector.
- No transformer ratio trade-off; gain and RIAA equalization can be optimized in a single tube circuit.
- Potentially lower cost and simpler mechanical construction if the tube circuit meets the noise target.

### Disadvantages and risks
- Approximately 62–67 dB total phono gain is needed for the cited cartridge outputs when the line stage contributes 10 dB and the target output is 2 V RMS.
- First-stage tube noise, grid-current noise, source resistance noise, heater hum, magnetic coupling and microphonics are critical.
- Achieving adequate overload margin and low distortion at high gain is difficult.
- A low-noise tube stage must be proven by noise analysis and physical measurement; a tube's catalog “low noise” claim is not an input-referred noise specification.
- Multiple gain stages increase coupling, stability, grounding and power-supply requirements.

## 7. Source-resistance noise baseline and overload analysis

At 293 K, using the published nominal source-impedance values as first-order resistive proxies, the ideal thermal-noise density is approximately \(\sqrt{4kTR}\):

| Cartridge | Nominal source impedance used as resistive proxy | Noise density | Integrated 20 kHz rectangular-band noise | Signal/source-noise ratio (simplified) |
|---|---:|---:|---:|---:|
| Denon DL-103 | 40 Ω | 0.805 nV/√Hz | 0.114 µV RMS | 68.4 dB for 0.3 mV |
| Ortofon Quintet Red | 7 Ω | 0.337 nV/√Hz | 0.0476 µV RMS | 80.4 dB for 0.5 mV |

An ideal SUT multiplies both the cartridge signal and its resistance noise by the turns ratio. At the secondary, the cartridge-resistance contribution alone becomes approximately 1.82 µV RMS for the Denon at 1:16 and 1.52 µV RMS for the Ortofon at 1:32, over the same simplified 20 kHz rectangular bandwidth. The 47 kΩ secondary load, transformer winding resistance/loss, and the tube input stage add further noise; loading also attenuates the signal. These numbers are not a complete phono S/N prediction. The published impedance figures are not necessarily identical to DC winding resistance or purely resistive impedance across frequency; confirm actual cartridge DCR and impedance versus frequency before final noise design. The calculation uses the resistive proxy only.

This explains the SUT's principal advantage: it raises the cartridge signal relative to the following tube stage's input-referred noise. It does not improve the cartridge's own source-limited SNR. A direct active tube MC input would need exceptionally low input-referred noise relative to the cartridge's 0.805 nV/√Hz (Denon) or 0.337 nV/√Hz (Ortofon) source-resistance noise density. That is a demanding target for a tube-only input stage and must be proven rather than assumed.

### Overload analysis requirements

A SUT does not improve the cartridge's own source-limited signal-to-noise ratio: it raises the cartridge signal and its source impedance/noise together. Its advantage is that it raises the signal relative to the following active stage's input-referred noise. Therefore, compare the complete input-referred noise of:
1. cartridge resistance/impedance and cable;
2. SUT winding resistance, loss, magnetic/core noise and environmental pickup;
3. E88CC MM input stage grid/input noise and RIAA network thermal noise;
4. direct active MC tube stage input noise and all following stages.

Use the actual RIAA transfer function when integrating noise; do not assume a flat 20 kHz noise bandwidth for the phono stage.

Overload must be checked at:
- cartridge reference velocity;
- representative high groove velocity and transient peaks;
- low-frequency record warp/subsonic content;
- high-frequency transient content;
- maximum allowed output at the following line stage.

The project has not yet approved a phono overload or noise acceptance value. Establish candidate values in G2 from source/cartridge use cases, then seek approval before making them baseline requirements.

## 8. Preliminary recommendation

Carry **a dual-ratio 1:16 / 1:32 SUT feeding the E88CC-input / buffered N1 / ECC83S-output MM/RIAA stage** as the leading MC architecture candidate. The ratio/load arithmetic is favorable for the cited Denon DL-103 (40 Ω, 0.3 mV) and Ortofon Quintet Red (7 Ω, 0.5 mV) examples using a provisional 47 kΩ secondary load:
- 1:16 → 183.6 Ω cartridge load for the Denon; this also presents a permissible 183.6 Ω load to the cited Ortofon.
- 1:32 → approximately 46.5 Ω at a fixed 47 kΩ load for the Ortofon; this fixed-load setting is below the Denon's ≥100 Ω recommendation, but 1:32 can meet the nominal 100 Ω target with the corrected 116 kΩ external E96 resistor and 47 kΩ MM load removed.

The 1:32 ratio gives the Ortofon more signal relative to the MM stage's own noise, but it also raises the signal presented to the E88CC input by 6 dB versus 1:16. The actual choice must be checked against groove-velocity overload and SUT low-frequency core limits. For a conservative shared default covering both cited cartridges, 1:16 remains the candidate. 1:32 is an optional high-gain setting for the 7 Ω Quintet Red; it can also meet the DL-103's ≥100 Ω loading minimum with a switched secondary load, but remains a nonpreferred conditional alternative for the 40 Ω cartridge until source-impedance matching, loaded response, noise and overload are checked.

The Lundahl LL1941 is the first transformer candidate to evaluate; LL1678 is a flexible alternative. Do not select either transformer until its actual loaded frequency response, winding resistance, noise, magnetic pickup, distortion and cost are compared. Keep a direct active tube MC stage as the alternative and calculate its input-referred noise before rejecting it.

This recommendation is a proposal only. The MC input load range, exact 47 kΩ secondary load, transformer type, ratio switching and gain are not approved decisions.

## 9. Safety, EMC and verification

- The MC input is exceptionally sensitive; keep its wiring physically separated from mains, transformer magnetic fields, rectifier charging pulses, relay coils and Bluetooth/RF circuitry.
- Transformer shields and cartridge return wiring must be integrated into a full chassis/PE/signal-ground current-loop plan. Protective earth must never be lifted.
- No high-voltage work or live probing is authorized for unqualified personnel.
- Verify transformer orientation and magnetic pickup in the physical enclosure; SPICE cannot predict this.
- Build a test fixture or prototype only under competent engineering supervision and with a defined safe measurement plan.

Simulation/measurement plan:
- Calculate transformer reflected load, winding resistance and gain for each ratio/load.
- AC model the SUT using sourced winding resistance, magnetizing inductance, leakage inductance and capacitance; document any parameters not provided by the manufacturer.
- Simulate MM/RIAA response with actual source/load impedances and tolerance.
- Compare active MC noise analytically and with a validated model where possible; model limitations must be explicit.
- Measure input-referred noise, hum, RIAA response, overload and distortion on a properly constructed prototype.
- Repeat with representative cartridge/source impedance networks.

No SPICE simulation, physical measurement or safety review has been performed for this note.

## 10. Sources

- Lundahl, Moving Coil Input Transformers and ratio-selection guidance: https://www.lundahltransformers.com/moving-coil-input/
- Lundahl LL1941 manufacturer datasheet: https://www.lundahltransformers.com/wp-content/uploads/datasheets/1941.pdf
- Lundahl LL1678 manufacturer datasheet: https://www.lundahltransformers.com/wp-content/uploads/datasheets/1678.pdf
- Ortofon MC Quintet Red official specifications: https://ortofon.com/products/mc-quintet-red
- Denon DL-103 official owner's manual: https://www.denon.com/on/demandware.static/-/Library-Sites-denon_apac_shared/default/dw78e89003/downloads/dl-103-owners-manual-global.pdf
- John Broskie, “Phono Preamps at Last” (split passive-RIAA insertion-loss discussion): https://www.tubecad.com/2007/09/blog0118.htm

**Evidence classification:** Manufacturer specifications and transformer data are source-based. Reflected-load and gain figures are analytical calculations. Architecture recommendation is engineering judgment. No simulation or measurement is claimed.


## 11. Loaded LL1941 DCR follow-on — 2026-11-30

The ideal turns-ratio output estimates in Sections 3 and 8 are superseded for the LL1941 candidate by `docs/G2_LL1941_LOADED_MC_SUT_SCREEN_REV0_2.md` revision 0.3. That follow-on includes the published primary and secondary winding DCR and the provisional 47 kΩ secondary load.

Key corrected results:
- LL1941 effective cartridge load: approximately 186.0 Ω at 1:16 and 46.5 Ω at 1:32.
- DL-103 at 1:16: 3.899 mV loaded secondary signal, approximately 0.459 V phono output and 1.451 V system output under the provisional gain assumptions.
- Quintet Red at 1:32: 13.726 mV loaded secondary signal, approximately 1.615 V phono output and 5.107 V system output under the same assumptions.
- The 1:32 DL-103 configuration is unsuitable with the fixed 47 kΩ secondary load because 46.5 Ω is below its manufacturer's ≥100 Ω recommendation; the corrected 116 kΩ / 1.24 MΩ external E96 networks (with the 47 kΩ MM load removed) meet the nominal 100 Ω / 500 Ω targets at 1 kHz.
- The follow-on also includes a source-plus-transformer DCR/load thermal-noise screen. It is not a full phono S/N prediction.

The LL1941 loaded calculations remain first-order resistive estimates: no magnetizing/leakage inductance, winding capacitance, core nonlinearity, frequency-dependent cartridge impedance, tube noise, SPICE simulation or physical measurement is included. No transformer, load or MC topology is approved.


## 12. Shared MM/RIAA gain correction — 2026-11-30

The integrated shared MM/RIAA gain is corrected from approximately 41.35 dB to 41.41 dB. The former gain calculation counted the E88CC follower's approximately 90 Ω output resistance twice. The loaded LL1941 values above are updated in `docs/G2_LL1941_LOADED_MC_SUT_SCREEN_REV0_2.md` revision 0.3. Ideal-ratio outputs in Section 3 are also updated to the corrected 41.412 dB gain. Cartridge loading conclusions and the LL1941 loaded secondary signal calculations are unchanged.


## LL1941 1 kHz first-follower overload follow-on — 2026-11-30T23:55:00+02:00

The original first-follower overload screen in docs/G2_LL1941_MC_INPUT_OVERLOAD_SCREEN_REV0_1.md was corrected on 2026-12-01. It had treated the Q2 cathode as fixed and added the full grid signal to quiescent Vgk. The corrected phase-resolved Koren calculation gives Q2 maximum Vgk at 5× of approximately −1.621 V (DL-103 1:16), −1.598 V (Quintet Red 1:16) and −1.558 V (Quintet Red 1:32). The former +0.207 V / −0.619 V / −1.120 V values and the derived 4.44× boundary are withdrawn.

Carry 1:16 as the conservative shared LL1941 ratio candidate for the two reference cartridges because it satisfies both cited cartridge loading recommendations. Do not reject 1:32 on the former Q2 grid-boundary result; retain it as a conditional higher-gain Quintet Red option pending complete Q3/Q4, line-stage, transformer core/response, noise and full-band overload analysis. This remains a 1 kHz Koren-model screen, not a grid-current model or transient simulation. The 5× stress multiplier is an engineering assumption, not an approved groove-velocity requirement.


## Shared MM/RIAA final-follower overload correction — 2026-11-30T23:58:00+02:00

The earlier ECC83S final-follower overload conclusion has been withdrawn. It treated the Q4 cathode as fixed and applied the full grid signal to Vgk. The corrected phase-resolved Koren calculation in docs/G2_MM_FINAL_FOLLOWER_HEADROOM_FAILURE_SCREEN_REV0_1.md shows the ECC83S cathode follower remains below Vgk=0 at the cited 1 kHz reference and 5× stress cases, including Quintet Red / LL1941 1:16 and 1:32. The former 0.541 V RMS grid limit is invalid.

The original ECC83S Q4 remains the reference candidate pending complete loading, full-band overload, noise and tolerance analysis. The ECC99 parallel follower is an optional exploratory alternative, not a required redesign. The 1:16 SUT ratio recommendation remains a conservative loading choice; 1:32 remains conditional for the Quintet Red because its higher output still needs line-stage and transformer overload checks. No replacement tube or operating point is approved.


## LL1941 ratio disposition after ECC99 Q4 redesign — 2026-11-30T23:59:58+02:00

The ECC99 Q4 full-chain headroom screen was corrected on 2026-12-01 to calculate instantaneous Vgk from grid minus cathode voltage. At 5× Quintet Red / LL1941 1:16, the corrected Q1/Q2/Q3/Q4 maximum Vgk values are approximately −2.410/−1.598/−0.952/−7.129 V. At 1:32 they are approximately −2.380/−1.558/−0.874/−6.838 V. Q3, the bypassed common-cathode post-RIAA stage, is closest to the approximate Vgk=0 marker in both cases. The former Q2/Q4 positive-grid failure conclusions are withdrawn. See docs/G2_ECC99_PHONO_FULL_CHAIN_1KHZ_HEADROOM_SCREEN_REV0_1.md.

Carry LL1941 1:16 as the conservative shared MC ratio candidate. Retain 1:32 as a conditional high-gain option for the Quintet Red, and only a nonpreferred DL-103 alternative when a switched secondary load presents at least 100 Ω. The latter still requires source-impedance, loaded-response, noise and overload validation. This is still a 1 kHz Koren-based screen with an assumed 5× signal multiplier, not final nonlinear or frequency-dependent overload validation.


## PH-003 load selection and LL1941 grounding follow-on — 2026-12-01

The fixed 47 kΩ secondary load used in the existing LL1941 comparison reflects approximately 186.1 Ω to the cartridge at 1:16 and 46.5 Ω at 1:32. Both are within the proposed 40–500 Ω range, but neither equals the proposed approximately 100 Ω nominal target. A selectable load network is therefore needed if PH-003 is to provide more than the two ratio-dependent fixed values.

Nominal E96 examples, including the standard 47 kΩ MM input load where it remains connected:
- 1:16: 12.1 kΩ || 47 kΩ gives 40.009 Ω; 53.6 kΩ || 47 kΩ gives 100.240 Ω; 127 kΩ replacing 47 kΩ gives 498.514 Ω.
- 1:32: 287 kΩ || 47 kΩ gives 40.045 Ω; 102 kΩ replacing 47 kΩ gives 100.214 Ω; 511 kΩ replacing 47 kΩ gives 499.629 Ω.

The MC load switch must therefore be able to parallel or replace the MM 47 kΩ termination. These nominal values are not an approved resistor bank; transformer/resistor/contact tolerances and loaded frequency response remain unmodelled.

The LL1941 manufacturer drawings also prescribe different primary grounding for 1:16 (primary centre tap; unbalanced coaxial cartridge ground through pin 2, not pins 1+4) and 1:32 (primary “cold”). For an unbalanced phono preamp, pins 9 and 8 are connected to input ground in both cases; pin 8 is can/core. Ratio switching must coordinate primary winding topology, primary ground reference and secondary-load selection. The can/core, signal-ground, chassis and PE bonding still require a grounding-plan review. See docs/G2_LL1941_LOADED_MC_SUT_SCREEN_REV0_2.md Sections 12–13.

No ratio, load value, relay arrangement or grounding scheme is approved by this follow-on.


### Denon DL-103 at 1:32 with selectable secondary load

**Supersession note (2026-12-02):** The 102 kΩ / 511 kΩ values and reflected-load/output figures in this historical subsection use the resistive-only network. Section 12 gives the corrected complete-MM-interface E96 values and supersedes this subsection for selectable-load decisions.

The earlier statement that 1:32 is unsuitable for the DL-103 applies only to the fixed 47 kΩ secondary load (46.50 Ω reflected). With the PH-003 load options, 1:32 can present 100.214 Ω using a 102 kΩ secondary load or 499.629 Ω using 511 kΩ; both meet the DL-103 manufacturer's ≥100 Ω recommendation. The 40.045 Ω setting remains unsuitable for this cartridge.

For the 100 Ω and 500 Ω settings, the loaded SUT output at 5 cm/s is approximately 6.820 mV and 8.878 mV respectively. The 50 kΩ-load phono outputs are approximately 0.776 V and 1.001 V RMS. Conditional 5× low-frequency analysis predicts Q4 (V_{gk}=0) crossings at approximately 105.11 Hz and 145.92 Hz. The higher ratio is therefore feasible in loading terms but raises signal and reduces overload margin. These remain model-only results, not an approved ratio selection.


## 12. Corrected complete-interface selectable-load reconciliation — 2026-12-02

The switched-load resistor values and the Section 11 loaded-output/crossing results above are superseded by the corrected complete-MM-interface E96 calculations. The fixed-47-kΩ comparisons in Sections 3 and 11 remain valid only for that fixed load.

For the corrected selectable settings:
- 1:32 / 100 Ω target: 116 kΩ external secondary resistor, 47 kΩ MM load removed; cartridge-referred real impedance is approximately 101.827 Ω at 1 kHz.
- 1:32 / 500 Ω target: 1.24 MΩ external secondary resistor, 47 kΩ MM load removed; cartridge-referred real impedance is approximately 501.226 Ω at 1 kHz.
- The corresponding loaded phono outputs at nominal cartridge output are approximately 0.8067 V RMS and 1.0504 V RMS with the corrected 100 kΩ maximum-volume phono output load.
- At 20 kHz the nominal cartridge-referred magnitude falls to approximately 70 Ω and 94 Ω respectively because of the complete interface capacitance; these are frequency-dependent complex loads, not broadband resistors.
- Corrected primary-referred Lm requirements for ≤1.00 dB additional loss at 20 Hz are 0.451833 H and 0.587276 H respectively. The 1:32 Lm value remains unmeasured and unsupported by a manufacturer low-frequency response specification.

The corrected 5× four-triode screen gives 4.0326 V RMS and 5.2503 V RMS phono outputs for DL-103 1:32 / 100 Ω and 500 Ω. The D-026/ECC99 cascade is numerically solvable for those DL-103 cases in the current model, but the high output levels and the 1:32 low-frequency/complex-load uncertainties remain. The three 1:32 Quintet Red cases are outside the current D-026 solver's solution domain at maximum volume; no RCA output is inferred for those cases.

See `docs/G2_LL1941_COMPLETE_MM_INTERFACE_LOAD_RECONCILIATION_REV0_1.md`, `docs/G2_LL1941_LOADED_LM_REQUIREMENT_REV0_1.md`, `docs/G2_LL1941_FREQUENCY_DEPENDENT_LOAD_SWEEP_REV0_1.md`, `docs/G2_MM_FULL_CHAIN_SELECTABLE_LOAD_1KHZ_SCREEN_REV0_1.md` and `docs/G2_G3_G4_MC_PHONO_FULL_CASCADE_SCREEN_REV0_1.md`.

**Disposition:** the 1:16 LL1941 connection remains the conservative default candidate. 1:32 remains an unapproved sensitivity option; no load or ratio is selected. G2 remains OPEN.
