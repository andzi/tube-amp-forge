# G2 — MM Input Passive-Network Thermal-Noise Screen

**Revision:** 0.1  
**Status:** Analytical noise-source screen; proposal only  
**Recorded:** 2026-11-30T22:22:04+02:00 (Europe/Vilnius; Git commit timestamp)  
**Gate:** G2 PHONO MM/MC  
**Calculation:** `analysis/phono/mm_input_thermal_noise.py`

## 1. Objective

Quantify the thermal noise contributed at the E88CC input grid by the representative MM cartridge source and the passive input network. The model includes the cartridge's nominal series resistance/inductance, the candidate 49.3 kΩ shunt load, the 2.2 µF input coupling capacitor, the 1 MΩ grid-leak resistor, and the two existing total-input-capacitance estimates.

This is an input-network calculation only. It does not predict the tube's noise, RIAA-weighted output noise, complete phono-stage S/N, hum, microphonics or measured performance.

## 2. Model and assumptions

| Parameter | Value |
|---|---:|
| Temperature | 293.15 K |
| Cartridge series resistance | 1.300 kΩ |
| Cartridge series inductance | 0.700 H |
| Input shunt resistor | 49.3 kΩ |
| Grid-leak resistor | 1.00 MΩ |
| Input coupling capacitor | 2.2 µF |
| Total shunt capacitance, JJ-typical estimate | 81.24 pF |
| Total shunt capacitance, Koren estimate | 99.93 pF |
| Integration bandwidth | 20 Hz–20 kHz |
| Frequency points | 300,001 logarithmically spaced |

The 81.24 pF and 99.93 pF cases are the two estimates previously documented: JJ typical interelectrode capacitances plus the assumed 50 pF fixed shunt, and third-party Koren model capacitances plus that same fixed shunt. Neither is a guaranteed upper/lower bound. The 49.3 kΩ load is the actual candidate-netlist resistor; the 1 MΩ grid leak is coupled through the 2.2 µF capacitor.

All resistors are assumed at the same temperature. The cartridge inductor and capacitors are ideal. Dielectric loss, wiring loss, relay resistance, tube noise and power-supply coupling are omitted.

## 3. Calculation method

At each frequency, the passive input network is represented by the cartridge impedance:

\[
Z_C=R_C+j2\pi fL_C
\]

and total input-node admittance:

\[
Y=\frac{1}{Z_C}+\frac{1}{R_L}+j2\pi fC_T+
\frac{1}{R_G+1/(j2\pi fC_{couple})}
\]

The individual resistor-noise contributions are referred to the input node by superposition. Their power spectral densities are summed because the sources are uncorrelated, then integrated over the stated flat bandwidth.

An independent equilibrium check uses the fluctuation-dissipation relation for a passive network whose resistors are all at the same temperature:

\[
S_v(f)=4kT\,\Re\{Z_{th}(f)\},\qquad Z_{th}=1/Y
\]

The two methods agree to the reported numerical precision.

## 4. Results

All values are RMS input-node noise over a flat 20 Hz–20 kHz bandwidth.

| Noise contribution | 81.24 pF case | 99.93 pF case |
|---|---:|---:|
| Cartridge winding resistance | 0.520 µV | 0.528 µV |
| 49.3 kΩ input load | 2.770 µV | 2.821 µV |
| 1 MΩ grid leak via 2.2 µF | 0.615 µV | 0.626 µV |
| **RSS total** | **2.885 µV** | **2.938 µV** |
| Total spectral density at 1 kHz | 5.166 nV/√Hz | 5.168 nV/√Hz |
| Independent equilibrium result | 2.885 µV | 2.938 µV |

The 49.3 kΩ shunt-load resistor is the largest contributor in this *flat-band input-node* calculation. The total changes by approximately 1.85% between the two capacitance estimates.

## 5. Interpretation and limitations

- These figures are not a complete MM-stage noise result. The tube's input voltage/current noise, cathode/plate resistor noise, RIAA-network resistor noise, following-stage noise and supply hum are not included.
- The 20 Hz–20 kHz rectangular integration is not RIAA weighted. It must not be used directly as an S/N prediction or compared with the project's line-stage A-weighted S/N requirement.
- The cartridge model is a nominal series R-L approximation. Actual cartridge impedance, winding losses and mechanical/electromechanical behavior are frequency dependent.
- The total capacitance is a first-order Miller estimate, not a measured input capacitance. The Miller equivalent itself varies with frequency and tube operating point.
- The coupling capacitor is ideal and has no dielectric absorption or leakage.
- No SPICE simulation, physical measurement or prototype test was performed.

## 6. Next required work

1. Obtain or develop a defensible E88CC input-noise model. The DC Koren model does not provide tube noise.
2. Add thermal noise from the actual RIAA network and following stages, then integrate the complete output-noise spectrum with the realized RIAA transfer.
3. Include cartridge impedance and representative cable capacitance; compare the source-noise and amplifier-noise contributions over the intended cartridge envelope.
4. Calculate overload/headroom separately; noise calculations do not establish large-signal performance.

No input load, tube, circuit value or noise acceptance target is approved by this screen. G2 remains open.
