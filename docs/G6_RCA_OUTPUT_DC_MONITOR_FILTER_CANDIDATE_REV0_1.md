# RCA Output DC Monitor — Candidate Filter and Trip-Time Screen

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** Candidate protection architecture; threshold/filter/relay not approved  
**Affected requirements:** OUT-008, SAFE-004, SAFE-005  
**Calculation:** `analysis/safety/output_dc_monitor_filter_screen.py`

## 1. Objective

Translate the calculated ECC99 output-coupling-capacitor short fault into a candidate DC-monitor filter, threshold and electrical response-time envelope. Preserve normal 10 Hz full-level audio while detecting the approximately 100 V DC fault at the internal RCA bus.

## 2. Fault input

The preceding loaded capacitor-short screen gives an RCA bus fault of approximately 98.23–100.22 V DC into 10 kΩ, with up to 4.56 W plate dissipation in the affected ECC99 section. The monitor must sense this internal bus **before** the series output relay so opening the relay does not isolate the detector.

The maximum normal output is 5 V RMS. At the 10 Hz lower response limit this is 7.071 V peak. Normal output DC offset and warm-up drift have not yet been measured.

## 3. Candidate detector chain

**Proposal only:**
1. Per-channel high-impedance 10:1 divider (illustrative 900 kΩ / 100 kΩ).
2. Two buffered first-order low-pass poles, each 1 Hz.
3. Window comparator with a ±0.1 V threshold after the divider, equivalent to ±1.0 V DC at the RCA bus.
4. Latched fault state; relay drive de-energizes on either polarity fault or loss of monitor power.
5. Normally-open series output relays, with two independent series disconnect elements per channel so one welded contact does not defeat isolation.
6. Monitor sensing remains connected to the internal bus upstream of the relay contacts.

For a 900 kΩ / 100 kΩ divider, (R_{TH}=90,k\Omega). Each buffered 1 Hz RC pole therefore uses approximately:

[
C=\frac{1}{2\pi f_cR_{TH}}=1.77\ \mu F
]

The two poles are separated by a buffer so their loading does not change the intended corner frequency. These are illustrative values only; actual resistor voltage ratings, capacitor leakage, comparator input protection and filter tolerances require component-level design.

## 4. Audio rejection and fault response

Two identical buffered 1 Hz poles have:

[
|H(f)|=\frac{1}{1+(f/1\,Hz)^2}
]

At 10 Hz:
- attenuation = 0.009901 (−40.09 dB);
- 5 V RMS audio becomes 0.707 V peak after the divider;
- after the two-pole filter, detector ripple is approximately 7.00 mV peak;
- the proposed 100 mV detector threshold is 14.3 times larger.

For a 100.215 V DC step at the RCA bus, the divider produces 10.02 V. The two-pole step response is:

[
y(t)=1-e^{-\omega t}(1+\omega t),\qquad \omega=2\pi\cdot1\,Hz
]

The filtered detector signal reaches the proposed 0.1 V threshold (equivalent to 1 V at the RCA bus) after approximately **23.62 ms**.

If a selected relay opens within 10 ms, the candidate electrical detection-plus-opening interval is approximately **33.62 ms**. This is not a validated relay time or a proven safe thermal-clearing time.

## 5. Engineering disposition

Carry the following for detailed design review:
- monitor both positive and negative DC;
- candidate bus trip threshold ±1 V;
- two buffered 1 Hz low-pass poles;
- latch fault and require deliberate reset;
- normally-open, de-energize-to-mute relay drive;
- two independent series disconnect elements per channel;
- sense the internal bus upstream of the relays;
- candidate relay opening time ≤10 ms after comparator trip.

Before selection, measure normal DC offset and warm-up drift, verify full-level 10 Hz audio immunity across component tolerances, determine power-amplifier DC tolerance, and verify comparator/relay tolerances. The ECC99's short-duration plate overload and cathode-resistor thermal response must be checked against manufacturer data; the 33.62 ms electrical response alone does not establish safety.

The output monitor must also survive the actual fault voltage and not inject a damaging current into the RCA bus. The 900 kΩ divider should be implemented as a voltage-rated resistor string after maximum output fault voltage and transients are known.

No detector, threshold, filter component, relay, startup delay or safety decision is selected. SAFE-004 remains OPEN.

## 6. Reproduction and limitations

Run:

`python3 analysis/safety/output_dc_monitor_filter_screen.py`

The calculation assumes ideal buffered RC poles and an ideal DC step. It excludes comparator offset/tolerance, filter capacitor leakage/tolerance, relay operate/release spread, contact arcing, power-supply startup, audio crest-factor extremes, tube thermal transients and hardware behavior. No SPICE simulation, physical measurement or qualified safety review is claimed.

Sources:
- `docs/G4_ECC99_OUTPUT_CAPACITOR_SHORT_LOADED_FAULT_REV0_1.md`
- `docs/G6_SAFETY_ARCHITECTURE_AND_HAZARD_REGISTER.md`
- `docs/REQUIREMENTS.md`
