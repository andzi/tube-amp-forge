# G2 — MM Integrated Partial Noise Budget

**Revision:** 0.1  
**Recorded:** 2026-11-30T23:06:39+02:00 (Europe/Vilnius)  
**Status:** Analytical partial-noise estimate; proposal only  
**Gate:** G2 PHONO MM/MC — OPEN

## 1. Objective and scope

Combine the existing MM cartridge/input passive-network thermal-noise screen, passive N1 RIAA resistor-noise screen and Blencowe empirical tube shot/flicker-noise screen at one common output reference plane and one common bandwidth.

Affected requirements: IN-002, PH-001, PH-002 and PH-005. PH-002's 47 kΩ / 100 pF loading detail remains proposed and unapproved. No PHONO S/N acceptance limit or complete PHONO measurement bandwidth has been approved.

This report is deliberately a **partial noise budget**. It does not claim a complete noise floor, S/N compliance, tube-population prediction, SPICE noise result or physical measurement.

## 2. Inputs, source and assumptions

### 2.1 Circuit and cartridge model

The existing candidate MM chain is used without changing its values:

- E88CC input common-cathode stage and E88CC RIAA cathode follower.
- Passive N1 RIAA network: R1 = 10.2 kΩ, R2 = 806 Ω, C1 = 293 nF, C2 = 100 nF.
- ECC83S post-RIAA gain stage and final cathode follower.
- Input model: 1.3 kΩ + 700 mH cartridge series R-L, 49.3 kΩ shunt load, 2.2 µF coupling capacitor, 1 MΩ input grid return and 50 pF fixed connector/shunt capacitance.
- Post-RIAA grid model: 1 MΩ || 170 pF.
- RIAA output reference plane: final phono output into the existing 100 kΩ analysis load.

The cartridge values are a representative Ortofon 2M Red proxy used by the existing analysis, not a universal MM cartridge specification. Total cartridge capacitance cases of 150, 200, 250 and 300 pF are sensitivity scenarios, not approved loading settings. Cable capacitance is solved as total minus fixed and Miller capacitance.

### 2.2 Tube-noise model

Primary literature: Merlin Blencowe, “Noise in Triodes with Particular Reference to Phono Preamplifiers,” *Journal of the Audio Engineering Society*, Vol. 61, No. 11, pp. 911–916, November 2013. The complete six-page PDF was supplied in the project conversation and its text was reopened for this calculation. The PDF binary has **not** yet been committed to `docs/sources/`; repository archival remains outstanding.

For the paper's typical cathode temperature of 1000 K, the reported model is:

\[
S_{i_a}(f)=3.5\times10^{-20}\frac{g_m}{\sigma}
+\frac{K I_a^2}{f}
\quad [\mathrm{A^2/Hz}]
\]

\[
S_{e_g}(f)=\frac{S_{i_a}(f)}{g_m^2}
\quad [\mathrm{V^2/Hz}]
\]

The empirical constants used are:

| Triode | \(\sigma\) | \(K\) |
|---|---:|---:|
| ECC88 / 6DJ8 | 0.6 | 6.2 × 10⁻¹⁴ |
| ECC83 / 12AX7 | 1.0 | 3.8 × 10⁻¹⁴ |

The paper's ECC83 averaged data use both envelope sections in parallel. Its stated approximately 3 dB single-section penalty is applied as a factor of 2 to the ECC83 single-section noise PSDs.

The four candidate Q-points and gm values come from the existing third-party Koren model analysis, not from JJ guarantees or measured valves:

| Section | Ia | gm |
|---|---:|---:|
| E88CC input gain | 1.6313 mA | 4.3784 mS |
| E88CC RIAA follower | 12.0068 mA | 11.1429 mS |
| ECC83S post-RIAA gain | 0.6997 mA | 1.4167 mS |
| ECC83S final follower | 2.0091 mA | 1.9993 mS |

### 2.3 Thermal-noise conditions

- Resistor temperature: 293.15 K (20 °C).
- All terms are integrated over 200 Hz–20 kHz using 100,001 logarithmically spaced points.
- The 200 Hz lower limit is retained because that is the bandwidth of the Blencowe empirical measurements. No extrapolation of its 1/f model below 200 Hz is made.
- Noise sources are treated as mutually uncorrelated and RSS-combined.

## 3. Calculated results

### 3.1 Blencowe tube-noise contribution

Independent re-execution of the repository's transfer equations and the empirical PSD over 100,001 logarithmic points gives:

| Tube-noise source | Output contribution |
|---|---:|
| E88CC input gain | 36.4508 µV RMS |
| E88CC RIAA follower | 3.8510 µV RMS |
| ECC83S post-RIAA gain | 67.3505 µV RMS |
| ECC83S final follower | 0.9955 µV RMS |
| **Four-section RSS** | **76.6849 µV RMS** |

This reproduces the previous report's displayed values. It remains an average-historical-valve estimate, not a JJ-specific prediction.

### 3.2 N1 RIAA resistor contribution

The four-node complex admittance model propagates the thermal noise of R1, R2 and the ECC83S 1 MΩ grid-return resistor through the post-RIAA gain stage and final follower:

| Resistor | Output contribution |
|---|---:|
| R1 = 10.2 kΩ | 5.1376 µV RMS |
| R2 = 806 Ω | 11.7660 µV RMS |
| Post-RIAA grid return = 1 MΩ | 0.5558 µV RMS |
| **N1 resistor RSS** | **12.8508 µV RMS** |

The 90 Ω E88CC follower output resistance is treated as a noiseless source termination in this network calculation. Its tube-generated noise is represented separately by the Blencowe follower term; additional equivalent-source and resistor-noise effects are not asserted to be fully covered.

### 3.3 Cartridge/input passive-network contribution

The two-node admittance model includes the cartridge winding resistance, 49.3 kΩ shunt load and 1 MΩ input grid-return resistor. The output contributions are:

| Total cartridge capacitance | Cartridge R | 49.3 kΩ load | 1 MΩ grid | Input-network RSS |
|---:|---:|---:|---:|---:|
| 150 pF | 32.2076 µV | 66.8557 µV | 14.8286 µV | 75.6763 µV |
| 200 pF | 32.5077 µV | 68.3331 µV | 15.1570 µV | 77.1744 µV |
| 250 pF | 32.7947 µV | 69.1661 µV | 15.3423 µV | 78.0694 µV |
| 300 pF | 33.0697 µV | 69.5791 µV | 15.4341 µV | 78.5689 µV |

The 49.3 kΩ loading resistor is the largest included input-network thermal-noise contribution. This is a physical Johnson-noise consequence of the high-value shunt load; changing its value would also change cartridge loading and response, so this report does not propose a value change.

The two Miller-capacitance estimates (31.24 pF from JJ typical Cgk/Cga and 49.93 pF from the unvalidated Koren capacitance parameters) produce nearly identical noise results when total capacitance is held fixed, because cable capacitance is adjusted to preserve the same total. This does **not** show that actual cable and tube capacitances are interchangeable or known.

### 3.4 Known-source subtotal

RSS combination of the tube, input-network and N1 resistor terms gives:

| Total cartridge capacitance | Partial known-source RSS |
|---:|---:|
| 150 pF | 108.5017 µV RMS |
| 200 pF | 109.5518 µV RMS |
| 250 pF | 110.1841 µV RMS |
| 300 pF | 110.5386 µV RMS |

For the 200 pF case, the output-noise subtotal is approximately 109.55 µV RMS over 200 Hz–20 kHz. It is not a complete output-noise floor and must not be used as a final S/N specification.

## 4. Cross-checks

1. **Blencowe re-execution:** the four individual contributions and RSS total reproduce the prior calculation to the displayed precision using the same model parameters, transfer functions and integration band.
2. **Input-network equilibrium check:** at 20 Hz, 200 Hz, 1 kHz, 10 kHz and 20 kHz, the sum of the three resistor/source-noise contributions agrees with \(4kT\Re\{Z_{th}\}\) to relative error below \(5\times10^{-16}\).
3. **N1 equilibrium check:** at the same five frequencies, R1/R2/grid-resistor noise superposition agrees with the passive-network equilibrium result after subtracting the 90 Ω source termination's own thermal noise, to relative error below \(6\times10^{-16}\).
4. **Dimensional check:** the Blencowe PSD terms are in A²/Hz; division by gm² gives V²/Hz. Johnson current-noise PSDs are in A²/Hz; network transfer magnitudes squared convert them to output V²/Hz. Frequency integration gives V².

These are analytical and numerical cross-checks, not an LTspice simulation or physical validation.

## 5. Important omissions and uncertainty

The subtotal excludes:

- Thermal noise of the remaining stage resistors, including cathode resistors, plate resistors, grid stoppers and bias/reference networks not already counted.
- Any additional noise associated with the E88CC follower's finite output impedance beyond the separate empirical tube-noise model.
- B+ ripple, rectifier charging-current coupling, heater hum, ground-loop pickup, magnetic/electric field coupling, relay and wiring pickup, microphonics and mechanical effects.
- Noise from any downstream line-stage circuitry.
- Frequency-resolved noise variation among actual JJ tubes, tube ageing, interface resistance, gas/grid current and production spread.
- Noise below 200 Hz and above 20 kHz, A-weighting or any other final measurement weighting.

The Koren-derived Q-points and gm values have material model uncertainty, especially for E88CC. Blencowe's constants are averages from historical worldwide production and are not current JJ-specific guaranteed data. The thermal-noise calculation assumes 293.15 K and ideal passive components. No tube population or statistical confidence interval is represented.

## 6. Engineering disposition

**Classification:** analytical calculation / literature-based estimate / assumptions.  
**Status:** proposal only; no requirements or design values approved.

The result identifies three dominant modeled contributions: ECC83S post-RIAA intrinsic tube noise, the 49.3 kΩ MM input load resistor and E88CC input-stage intrinsic noise. It is useful for ranking further investigation, but it does not justify changing the input load, tube type, operating point or RIAA values.

## 7. Remaining work

1. Add thermal noise from all remaining stage resistors and bias/reference networks with a consistent reference-plane model.
2. Obtain frequency-resolved noise evidence at or near the four candidate operating points, or measure representative tubes under controlled conditions.
3. Define the intended MM cartridge compatibility envelope, connector/cable capacitance allocation and approved PH-002 loading values.
4. Define PHONO noise measurement bandwidth, weighting, cartridge/source termination and reference signal before any S/N claim.
5. Complete full-band nonlinear overload/headroom analysis through all four MM stages, including low-frequency RIAA boost/warp, high-frequency groove velocity and cartridge/cable envelope.
6. Complete MC SUT versus active-stage noise/headroom and supply-coupling comparison.
7. Compare shared filtered PHONO branch with dedicated rectifier/transformer using ripple and coupling calculations.

No SPICE simulation, physical noise measurement, tube characterization, qualified safety review or G2 gate closure is claimed.


## Stage-resistor thermal-noise correction — 2026-11-30T23:14:54+02:00

The original 108.50–110.54 µV RMS subtotal above omitted Q1/Q2/Q3/Q4 plate/cathode resistor noise and the 100 kΩ output-load resistor. The follow-on calculation in docs/G2_MM_STAGE_RESISTOR_NOISE_FOLLOWON_REV0_1.md adds these terms, with 37.7237 µV RMS RSS. The revised included-source subtotal is 114.8725–116.7984 µV RMS over the same 200 Hz–20 kHz band. The original subtotal is superseded; the revised value remains partial and excludes bias-reference, grid-stopper, capacitor, supply, heater and physical pickup noise.


## Follower grid-reference resistor correction — 2026-11-30T23:35:00+02:00

The previous corrected subtotal still omitted Q2 and Q4 1 MΩ grid-return resistor thermal noise to the proposed +80 V reference. The follow-on calculation in docs/G2_MM_GRID_REFERENCE_NOISE_FOLLOWON_REV0_1.md adds 48.6725 µV (Q2) and 17.3061 µV (Q4), RSS 51.6576 µV RMS. The current included-source MM subtotal is therefore 125.9532–127.7121 µV RMS for 150–300 pF total cartridge capacitance, 200 Hz–20 kHz unweighted. The prior 114.8725–116.7984 µV values are superseded. The reference supply's own noise and output impedance remain excluded.


## Applicability after ECC83S Q4 reassessment — 2026-12-01

The earlier rejection of the original ECC83S Q4 was withdrawn after correcting the cathode-follower Vgk calculation. The ECC83S Q4 with its 1 MΩ grid return remains the reference candidate, pending full-band overload, actual T-pad loading and noise-source completion. The original 100 kΩ noise budget remains a valid analytical baseline for that load. The proposed 50 kΩ load sensitivity is added below; neither output load is an approved volume-control interface. The actual T-pad resistor network noise is not included.


## Proposed 50 kΩ T-pad input-load sensitivity — 2026-12-01

All calculations were repeated with a 50 kΩ resistive output termination, representing the proposed T-pad input load. The 100 kΩ results above are retained as the comparison baseline.

### 50 kΩ load: common stage-noise groups

| Included group | Output noise |
|---|---:|
| Blencowe four-triode empirical noise | 76.3134 µV RMS |
| Q1–Q4 plate/cathode resistors and 50 kΩ output termination | 37.5410 µV RMS |
| Q2/Q4 1 MΩ grid-reference resistors | 51.4074 µV RMS |
| N1 RIAA resistors | 12.7885 µV RMS |

### 50 kΩ load: MM cartridge/input-network cases

| Total cartridge capacitance | Cartridge R | 49.3 kΩ load | 1 MΩ input grid | Input-network RSS | Partial all-source RSS |
|---:|---:|---:|---:|---:|---:|
| 150 pF | 32.0516 µV | 66.5319 µV | 14.7568 µV | 75.3097 µV | 125.3431 µV |
| 200 pF | 32.3503 µV | 68.0021 µV | 15.0836 µV | 76.8006 µV | 126.2445 µV |
| 250 pF | 32.6359 µV | 68.8311 µV | 15.2680 µV | 77.6913 µV | 126.7883 µV |
| 300 pF | 32.9095 µV | 69.2421 µV | 15.3594 µV | 78.1883 µV | 127.0935 µV |

The 50 kΩ termination changes the modeled partial all-source RSS from 125.9532–127.7121 µV RMS (100 kΩ case) to 125.3431–127.0935 µV RMS. The 1 kHz signal gain also falls by approximately 0.0422 dB, so the partial signal/noise ratio changes very little. The table uses the JJ-typical Miller estimate; the Koren-model Miller estimate (49.93 pF) changes the 50 kΩ input-network RSS by less than 0.001 µV in these total-capacitance cases.

This remains a partial 200 Hz–20 kHz unweighted estimate. It excludes the real +80 V reference source noise/output impedance, the actual T-pad resistor-network noise versus attenuation setting, component excess noise, B+ ripple, heater hum, magnetic/electric pickup, microphonics, noise outside 200 Hz–20 kHz and actual tube-population spread. The 50 kΩ load is a first-order termination assumption only.

The scripts analysis/phono/mm_integrated_partial_noise_budget.py, mm_stage_resistor_noise.py, mm_grid_reference_noise.py, mm_blencowe_noise_screen.py and mm_riaa_network_noise.py now accept an explicit output-load argument; the integrated script prints both 100 kΩ and 50 kΩ cases. The committed scripts were inspected after editing but have not been executed as files in this runtime. The reported 50 kΩ numbers were independently recalculated in Python from the stated complex transfer and noise equations. No SPICE noise simulation or physical measurement is claimed.


## Volume-control interface load clarification — 2026-12-01

A cross-document check against `docs/G3_VOLUME_CONTROL_COMPARISON.md`, Section 9, identifies an interpretation error in the label attached to the 50 kΩ sensitivity case above.

The proposed relay T-pad is a 50 kΩ matched network, but the stated source interface includes a **fixed 50 kΩ series resistor** ahead of the T-pad and a **50 kΩ buffer input termination** after it. With all variable T sections bypassed at maximum volume, the phono/source-selector output therefore sees approximately:

\[
R_{load}=50\,k\Omega+50\,k\Omega=100\,k\Omega
\]

before including source resistance and parasitics. Consequently:
- The 100 kΩ Q4 load calculation is the appropriate first-order candidate for the stated maximum-volume interface.
- The 50 kΩ calculation remains a useful direct-termination sensitivity case, but it is **not** the load presented by the documented complete T-pad interface at maximum volume.
- The previous description of the 50 kΩ case as representing the T-pad input termination is withdrawn; no calculated noise values are changed by this clarification.
- Noise generated within the complete T-pad ladder remains code-dependent and must be propagated through its actual relay state and downstream buffer transfer. The fixed-pad estimate in the G3 document is a separate downstream contribution and must not be conflated with Q4's output load.

This correction is an engineering clarification, not an approved volume-control architecture. The T-pad remains a proposal; source impedance, buffer input impedance, actual relay topology and parasitics still require integrated analysis.
