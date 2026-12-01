# G4 ECC99 Output Stage — Single-Fault Finding and Isolated-Branch Alternative

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** Material single-fault issue found in current topology; isolated-branch alternative is a proposal only  
**Affected design:** G4 parallel-ECC99 RCA cathode follower  
**Calculation:** analysis/rca/ecc99_independent_cathode_branch_proposal.py

## 1. Finding — current common-cathode topology

The current G4 candidate parallels both ECC99 sections through 22 Ω cathode ballasts into one 2.8 kΩ common cathode resistor. The grid reference is +96.4099 V and the nominal current is approximately 17.85 mA per section.

### 1.1 One section or cathode path opens

If one section, its grid stopper, or its 22 Ω cathode path opens, the remaining section is no longer operating at its normal two-section bias point. Solving the remaining section's DC equation with the existing Koren model gives:

| Quantity | Normal, two sections | One section open |
|---|---:|---:|
| Current in each active section | 17.85 mA | **35.03 mA** |
| Plate-to-cathode voltage | 149.67 V | 151.15 V |
| Grid-to-cathode voltage | −3.92 V | −2.45 V |
| Plate dissipation per active section | 2.67 W | **5.295 W** |

The one-section-open fault exceeds the conservative 3.5 W/section working limit by approximately 51% and also exceeds the 5 W value shown in another accessible JJ-branded datasheet copy. This is not acceptable as an unprotected parallel arrangement.

Increasing the individual cathode ballast alone does not solve the problem while preserving PERF-007. Approximately 1.48 kΩ ballast per section is required to bring the remaining section's plate dissipation down to 3.5 W in the open-section fault. The corresponding normal two-section output impedance rises to approximately 620 Ω, well above the 150 Ω limit.

### 1.2 Plate-to-cathode short

A plate-to-cathode short creates a direct B+-to-cathode-resistor fault path. A first-order resistive estimate for the existing topology is:

[
I_{fault}approxrac{250}{2800+22}=88.59 mathrm{mA}
]

[
P_{2.8k}approx I_{fault}^{2}cdot 2800=21.97 mathrm{W}
]

This estimate ignores the healthy section's contribution and the PSU's actual source impedance. It is sufficient to show that the present 2.8 kΩ resistor can be grossly overloaded before protection acts. A coordinated high-voltage DC current-limiting/fusing strategy is required; the PSU reservoir energy and fuse time-current/I²t behavior must be included.

**Disposition:** the current common-cathode parallel topology is not accepted as single-fault robust. G4 remains open.

## 2. Isolated-cathode branch alternative — proposal

A candidate topology was calculated to retain two-section normal performance while preventing one open section from forcing the other section to double its current:

- Each ECC99 section has its own 5.6 kΩ cathode resistor to ground.
- Each cathode drives the RCA output through its own 22 Ω series isolation resistor and 470 µF coupling capacitor.
- The two coupling capacitors join at the common RCA output bus, loaded by 10 kΩ.
- Each grid has a 2 MΩ return to the +96.41 V reference; the two returns in parallel preserve approximately 1 MΩ total D-026 loading.
- Each grid retains its own 1 kΩ stopper.
- The cathode nodes are not DC-tied; each section establishes its own bias current.
- The output capacitors are individually rated for the DC cathode potential; 250 V rating class is a proposal, not a component selection.

At 1 kHz the coupling-capacitor reactance is small relative to the branch impedances. The phase-domain calculation treats the capacitors as AC shorts for THD; the separate output-impedance calculation includes their 20 Hz reactance.

## 3. Calculated normal operation

Nominal Q point per section:

| Parameter | Result |
|---|---:|
| Anode current | 17.915 mA |
| Cathode voltage | 100.323 V |
| Plate-to-cathode voltage | 149.677 V |
| Grid-to-cathode voltage | −3.913 V |
| Small-signal branch output impedance, midband | 119.20 Ω |
| Two-branch parallel output impedance, midband | 59.60 Ω |

| RCA output | Grid drive per section | ECC99 THD | Average / peak plate dissipation | Average / peak 5.6 kΩ resistor power |
|---:|---:|---:|---:|---:|
| 1 V RMS | 1.0689 V RMS | 0.006187% | 2.681 / 2.704 W | 1.797 / 1.848 W |
| 5 V RMS | 5.3446 V RMS | 0.031062% | 2.676 / 2.785 W | 1.802 / 2.060 W |

Adding nominal D-026 THD magnitudes without cancellation gives 0.008681% at 1 V and 0.043693% at 5 V, below the existing 0.010% and 0.100% limits in this model.

## 4. One-section-open behavior of the alternative

With one section open, the remaining section's own 5.6 kΩ cathode resistor still sets its DC operating point. Its quiescent current remains approximately 17.915 mA and its average plate dissipation remains approximately 2.68 W; the other section's failure does not double its current.

| Quantity | One remaining section |
|---|---:|
| Midband output impedance | 119.20 Ω |
| Output impedance magnitude at 20 Hz, including 470 µF coupling capacitor | 120.39 Ω |
| THD at 1 V RMS | 0.008507% |
| THD at 5 V RMS | 0.042797% |
| Average plate dissipation at 5 V | 2.675 W |
| Peak plate dissipation at 5 V | 2.836 W |
| Average / peak cathode-resistor power at 5 V | 1.802 / 2.060 W |

The single remaining branch remains below the 150 Ω output-impedance limit and below the 3.5 W/section working plate-dissipation limit. Its 1 V THD plus nominal D-026 THD magnitude is approximately 0.0110%; performance compliance is not claimed during a fault. The safety benefit is that the remaining section is not over-dissipated.

With both branches active, the two 470 µF capacitors act approximately as 940 µF in parallel. With one branch open, the remaining 470 µF capacitor still gives the calculated 120.39 Ω output impedance at 20 Hz.

## 5. Remaining single-fault protections — not solved by this alternative

The isolated-branch topology resolves the open-section current-sharing fault, but it does not eliminate other single-fault hazards:

1. **Plate-to-cathode short:** one section can draw approximately (250/5600=44.64) mA through its 5.6 kΩ cathode resistor, dissipating approximately 11.16 W in that resistor. Per-section high-voltage DC fusing/current limiting and resistor pulse/thermal coordination remain mandatory.
2. **Output coupling capacitor short:** a shorted 470 µF capacitor can pass approximately 100 V DC to the RCA output bus. A DC-sensing output disconnect/relay or equivalent protection is required.
3. **Bias-reference overvoltage:** an open divider leg can drive the reference high. A fail-safe clamp and verified fault behavior are required.
4. **Grid-return open:** use redundant grid-return paths (the proposed two 2 MΩ returns per grid leave 2 MΩ if one opens).
5. **Cathode-resistor short/open:** open causes that section to cut off; short requires B+ current limiting because cathode current is no longer resistor-limited.
6. **Stored energy:** output coupling capacitors and B+ reservoirs require a defined discharge/verification procedure; bleeders alone do not prove discharge.

No fuse value is selected. Fuse coordination must use actual PSU source impedance, reservoir capacitance, normal current, startup current, DC interrupt rating and manufacturer time-current/I²t data.

## 6. Engineering disposition

- **Current common 2.8 kΩ / 22 Ω parallel stage:** do not carry forward as a single-fault-robust candidate without additional protection or topology change.
- **Independent 5.6 kΩ cathode branches with separate 22 Ω / 470 µF output branches:** carry as the preferred alternative for further engineering because it preserves normal THD/output-impedance performance and removes the demonstrated one-section-open over-dissipation.
- This alternative is a **proposal**, not an approved decision. Do not silently replace the existing G4 candidate.
- Before G4 can close: design the +96.41 V reference, per-section B+ protection, output DC protection, and complete single-fault analysis; then repeat the integrated D-026 MNA and nonlinear cascade with the actual topology.

## 7. Limitations

- Third-party Koren ECC99 model; no manufacturer curve validation across all operating points.
- No grid-current model, tube/section spread, aging, temperature, heater effects or PSU source impedance.
- THD is quasi-static phase-domain H2–H10 at 1 kHz; no SPICE, physical measurement or output-relay transient simulation.
- The 3.5 W/section plate limit remains a conservative working interpretation because accessible JJ-branded datasheet copies disagree on Wa and do not consistently clarify the per-section qualifier.
- No safety review is performed. This report identifies hazards; it does not certify the circuit safe.

No requirement or approved decision is changed.

## 8. Erratum — grid-return redundancy wording — 2026-12-01

Section 2 defines one 2 MΩ grid-return resistor per triode grid. Section 5 incorrectly describes this as “two 2 MΩ returns per grid” and therefore implies open-resistor redundancy that the documented circuit does not have. The circuit as originally described has **no redundancy against an open grid-return resistor on an individual grid**. That single-open fault can leave the affected grid without a defined DC reference and must not be treated as covered.

A candidate correction is two independent 3.9 MΩ resistors in parallel from each grid to the bias-reference node (1.95 MΩ nominal per grid). This preserves approximately the original two-grid-per-channel 1 MΩ total DC loading while retaining a DC return if one resistor opens. It is not approved or integrated; see `docs/G4_ECC99_BIAS_REFERENCE_TOLERANCE_AND_FAULT_SCREEN_REV0_1.md`.

No requirements or approved decisions are changed.

## 9. Erratum — 250 V output-coupling capacitor rating proposal — 2026-12-01

The 250 V rating class mentioned in Section 2 is withdrawn. A plate-to-cathode short in the associated ECC99 section can raise that cathode node toward B+, placing approximately the full B+ across its intact 470 µF output-coupling capacitor. Even the provisional B+ +5% case is 262.5 V, above 250 V, before high-line/no-load/startup overshoot is known.

The first-order stress calculation gives 47.35 mA and 12.43 W in the 5.544 kΩ cathode resistor at B+=262.5 V, and 16.19 J stored in a 470 µF capacitor charged to 262.5 V. See `docs/G4_ECC99_OUTPUT_CAPACITOR_FAULT_STRESS_REV0_1.md`. These values do not select a capacitor or resistor rating. The actual maximum B+ and fault-clearing time must be established from the completed PSU and protection design.

## 10. Added single-fault case — cathode resistor short — 2026-12-01

A shorted 5.6 kΩ cathode resistor leaves the grid near +96.41 V while the cathode approaches ground. The ECC99 Koren model omits grid current and becomes invalid in this positive-grid region; its 1 kΩ and 100 Ω partial-short results must not be used to size protection. The fault may not create RCA DC if the output coupling capacitor remains intact.

A per-section B+ overcurrent disconnect or independently justified current limiter is required for further design investigation. Fuse/limiter selection is blocked pending maximum B+, PSU source impedance/reservoir energy, tube grid-current data, thermal transient limits and time-current/interrupt-rating evidence. See `docs/G4_ECC99_CATHODE_RESISTOR_SHORT_FAULT_SCREEN_REV0_1.md`.

No fuse, limiter or component is selected.
