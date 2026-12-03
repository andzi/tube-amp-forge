#!/usr/bin/env python3
"""Generate the stereo LL1941/MM input schematic (legacy KiCad import format).

Pin numbering follows Lundahl LL1941 datasheet R101123. Footprints are
intentionally blank: the manufacturer's mechanical drawing must be reconciled
to the selected mounting/connector hardware before PCB assignment.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "hardware" / "phono_input"
OUT.mkdir(parents=True, exist_ok=True)

lib = ["EESchema-LIBRARY Version 2.4", "#encoding utf-8"]
def symbol(name, ref, pins, graphics):
    lib.extend(["#", f"# {name}", "#", f"DEF {name} {ref} 0 40 Y Y 1 F N",
                f'F0 "{ref}" 0 350 50 H V C CNN',
                f'F1 "{name}" 0 -350 50 H V C CNN',
                'F2 "" 0 0 50 H I C CNN', 'F3 "" 0 0 50 H I C CNN', "DRAW", *graphics])
    for number, pname, x, y, orient in pins:
        lib.append(f"X {pname} {number} {x} {y} 200 {orient} 50 50 1 1 P")
    lib.extend(["ENDDRAW", "ENDDEF"])

symbol("LL1941_10PIN", "T",
       [(str(i), f"P{i}", -700, 200-(i-1)*100, "R") for i in range(1,6)] +
       [(str(i), f"P{i}", 700, 200-(i-6)*100, "L") for i in range(6,11)],
       ['S -500 300 500 -300 0 1 10 f',
        'T 0 0 0 60 0 0 0 "LL1941 1:16" Normal 0 C C'])
symbol("Terminal2", "J", [("1","1",-300,100,"R"),("2","2",-300,-100,"R")],
       ["S -100 200 300 -200 0 1 10 f"])
symbol("R2", "R", [("1","1",-300,0,"R"),("2","2",300,0,"L")],
       ["S -200 100 200 -100 0 1 10 N"])
symbol("C2", "C", [("1","1",-300,0,"R"),("2","2",300,0,"L")],
       ["S -100 200 100 -200 0 1 10 N"])
symbol("RelaySPDT", "K", [("1","COM",500,0,"L"),("2","MC",-500,150,"R"),("3","MM",-500,-150,"R")],
       ["S -300 300 300 -300 0 1 10 N"])
symbol("RelayContact", "K", [("1","1",-300,0,"R"),("2","2",300,0,"L")],
       ["S -100 100 100 -100 0 1 10 N"])
symbol("NetTie2", "NT", [("1","IGND",-300,0,"R"),("2","TRUNK",300,0,"L")],
       ["S -100 100 100 -100 0 1 10 N"])
lib.extend(["#", "#End Library"])
(OUT/"TAF.lib").write_text("\n".join(lib)+"\n")

# Legacy Eeschema cache entries are keyed by "nickname_symbol".
# A byte-for-byte copy of TAF.lib therefore cannot resolve TAF:symbol IDs.
symbol_names = {"LL1941_10PIN", "Terminal2", "R2", "C2",
                "RelaySPDT", "RelayContact", "NetTie2"}
cache = []
for line in lib:
    if line.startswith("# ") and line[2:] in symbol_names:
        cache.append("# TAF_" + line[2:])
    elif line.startswith("DEF "):
        fields = line.split()
        if fields[1] in symbol_names:
            fields[1] = "TAF_" + fields[1]
        cache.append(" ".join(fields))
    else:
        cache.append(line)
(OUT/"stereo_phono_input-cache.lib").write_text("\n".join(cache)+"\n")

(OUT/"sym-lib-table").write_text('(sym_lib_table\n (lib (name "TAF")(type "Legacy")(uri "${KIPRJMOD}/TAF.lib")(options "")(descr "Tube Amp Forge project symbols"))\n)\n')

lines = [
 "EESchema Schematic File Version 4","LIBS:TAF","EELAYER 29 0","EELAYER END",
 "$Descr A3 16535 11693","encoding utf-8","Sheet 1 1",
 'Title "Tube Amp Forge — Stereo MM/MC Phono Input and LL1941 1:16"',
 'Date "2026-12-03"','Rev "0.1"','Comp "Tube Amp Forge"',
 'Comment1 "Functional stereo input capture; footprints intentionally unassigned pending hardware verification"',
 'Comment2 "IGND_IN isolated from PHONO_SIG_GND_TRUNK, chassis and PE at this boundary"',
 'Comment3 "Relay contacts are functional abstractions; coil/control implementation is outside this sheet"',
 'Comment4 "LL1941 pin numbers follow Lundahl R101123 component-side view"','$EndDescr'
]
counter = 0
def add(ref, typ, value, x, y, nets, coords):
    global counter
    counter += 1
    lines.extend(["$Comp", f"L TAF:{typ} {ref}", f"U 1 1 {counter:08X}", f"P {x} {y}",
                  f'F 0 "{ref}" H {x+100} {y-250} 50  0000 C CNN',
                  f'F 1 "{value}" H {x+100} {y-150} 50  0000 C CNN',
                  f'F 2 "" H {x} {y} 50  0001 C CNN', f'F 3 "" H {x} {y} 50  0001 C CNN',
                  f"\t1    {x} {y}", "\t1 0 0 -1", "$EndComp"])
    for pin, (px,py) in coords.items():
        xx, yy = x+px, y-py
        net = nets[pin]
        if net is None:
            lines.append(f"NoConn ~ {xx} {yy}")
        else:
            lines.extend([f"Text Label {xx} {yy} 0    40   ~ 0", net])

for channel, origin in (("L",500),("R",8000)):
    add("J_MC_"+channel,"Terminal2","MC RCA input",origin,1800,
        {"1":"MC_HOT_"+channel,"2":"IGND_IN"},{"1":(-300,100),"2":(-300,-100)})
    add("T"+("1" if channel=="L" else "2"),"LL1941_10PIN","LL1941 1:16",origin+1800,1800,
        {"1":"T1_PRI_CT_"+channel,"2":"IGND_IN","3":None,"4":"T1_PRI_CT_"+channel,
         "5":"MC_HOT_"+channel,"6":"T1_SEC_HOT_"+channel,"7":"T1_SEC_LINK_"+channel,
         "8":"IGND_IN","9":"IGND_IN","10":"T1_SEC_LINK_"+channel},
        {str(i):((-700,200-(i-1)*100) if i<=5 else (700,200-(i-6)*100)) for i in range(1,11)})
    add("J_MM_"+channel,"Terminal2","MM RCA input",origin,3300,
        {"1":"MM_HOT_"+channel,"2":"IGND_IN"},{"1":(-300,100),"2":(-300,-100)})
    add("K_SRC_"+channel,"RelaySPDT","MM / MC break-before-make",origin+3500,2500,
        {"1":"INPUT_NODE_"+channel,"2":"T1_SEC_HOT_"+channel,"3":"MM_HOT_"+channel},
        {"1":(500,0),"2":(-500,150),"3":(-500,-150)})
    add("R49_"+channel,"R2","49.3k",origin+5000,1800,
        {"1":"INPUT_NODE_"+channel,"2":"R49_SW_"+channel},{"1":(-300,0),"2":(300,0)})
    add("K49_"+channel,"RelayContact","NC",origin+6000,1800,
        {"1":"R49_SW_"+channel,"2":"IGND_IN"},{"1":(-300,0),"2":(300,0)})
    for ref,value,kref,y in (("R12_"+channel,"12.1k","K12_"+channel,2600),
                             ("R59_"+channel,"59.0k","K59_"+channel,3000),
                             ("R147_"+channel,"147k","K147_"+channel,3400)):
        add(ref,"R2",value,origin+5000,y,{"1":"INPUT_NODE_"+channel,"2":ref+"_SW"},
            {"1":(-300,0),"2":(300,0)})
        add(kref,"RelayContact","NO",origin+6000,y,
            {"1":ref+"_SW","2":"IGND_IN"},{"1":(-300,0),"2":(300,0)})
    add("C_SH_"+channel,"C2","50pF model allowance",origin+5000,4100,
        {"1":"INPUT_NODE_"+channel,"2":"IGND_IN"},{"1":(-300,0),"2":(300,0)})
    add("C_IN_"+channel,"C2","2.2uF",origin+5000,4700,
        {"1":"INPUT_NODE_"+channel,"2":"PHONO_RIAA_IN_"+channel},{"1":(-300,0),"2":(300,0)})
    add("R_GRID_"+channel,"R2","1M",origin+6000,4700,
        {"1":"PHONO_RIAA_IN_"+channel,"2":"IGND_IN"},{"1":(-300,0),"2":(300,0)})
    add("J_RIAA_"+channel,"Terminal2","To existing E88CC MM / RIAA input",origin+7200,4700,
        {"1":"PHONO_RIAA_IN_"+channel,"2":"IGND_IN"},{"1":(-300,100),"2":(-300,-100)})

add("J_GND_BOUNDARY","Terminal2","IGND_IN / PHONO_SIG_GND_TRUNK separate terminals",7800,6500,
    {"1":"IGND_IN","2":"PHONO_SIG_GND_TRUNK"},{"1":(-300,100),"2":(-300,-100)})
for y,note in (
 (7600,"STEREO INPUT / SIGNAL-GROUND INTERFACE"),
 (7900,"LL1941 per channel: pins 1-4 series link; pins 10-7 series link; pin 5 cartridge hot; pin 2 coax return; pin 6 secondary hot."),
 (8200,"Pins 8 (can/core) and 9 (secondary cold) return to IGND_IN. Pins 1+4 are NOT grounded. Pin 3 is NC."),
 (8500,"K_SRC is break-before-make. K49 NC; K12/K59/K147 NO and mutually exclusive."),
 (8800,"40 ohm label: K49 + K12. 100 ohm label: K49 + K59. 500 ohm label: K147 only (K49 open)."),
 (9100,"R49=49.3k; CSH=50pF model allowance; CIN=2.2uF; MM grid return=1M. Values remain candidate."),
 (9400,"J_GND_BOUNDARY exposes IGND_IN and PHONO_SIG_GND_TRUNK as separate terminals; no local link, chassis or PE connection is made."),
 (9700,"Transformer/connector footprints intentionally blank. Verify mechanical pin pitch/orientation before PCB assignment."),\n (10000,"MM mode: K49 closed; K12/K59/K147 open. This preserves the compensated 47k input termination.")):
    lines.extend([f"Text Notes 1000 {y} 0    60   ~ 0",note])
lines.append("$EndSCHEMATC")
(OUT/"stereo_phono_input.sch").write_text("\n".join(lines)+"\n")
print(f"Generated {OUT}: {counter} symbols, 2 LL1941 channels")
