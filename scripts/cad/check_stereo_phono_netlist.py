#!/usr/bin/env python3
"""Check the KiCad-exported XML netlist against the LL1941 pin schedule."""
import sys
import xml.etree.ElementTree as ET

root=ET.parse(sys.argv[1]).getroot()
nets={}
for net in root.findall(".//nets/net"):
    name=net.get("name")
    nets[name]={(n.get("ref"),n.get("pin")) for n in net.findall("node")}
def require(net, *nodes):
    actual=nets.get(net,set())
    missing=set(nodes)-actual
    if missing:
        raise SystemExit(f"FAIL {net}: missing {sorted(missing)}; got {sorted(actual)}")
for ref,ch in (("T1","L"),("T2","R")):
    require(f"T1_PRI_CT_{ch}",(ref,"1"),(ref,"4"))
    require("IGND_IN",(ref,"2"),(ref,"8"),(ref,"9"))
    require(f"MC_HOT_{ch}",(ref,"5"),("J_MC_"+ch,"1"))
    require(f"T1_SEC_HOT_{ch}",(ref,"6"),("K_SRC_"+ch,"2"))
    require(f"T1_SEC_LINK_{ch}",(ref,"7"),(ref,"10"))
    require(f"INPUT_NODE_{ch}",("K_SRC_"+ch,"1"),("R49_"+ch,"1"),
            ("R12_"+ch,"1"),("R59_"+ch,"1"),("R147_"+ch,"1"),("C_SH_"+ch,"1"),("C_IN_"+ch,"1"))
    require(f"MM_HOT_{ch}",("J_MM_"+ch,"1"),("K_SRC_"+ch,"3"))
    require(f"PHONO_RIAA_IN_{ch}",("C_IN_"+ch,"2"),("R_GRID_"+ch,"1"),("J_RIAA_"+ch,"1"))
    require("IGND_IN",("J_MC_"+ch,"2"),("J_MM_"+ch,"2"),("J_RIAA_"+ch,"2"))
require("IGND_IN",("J_GND_BOUNDARY","1"))
require("PHONO_SIG_GND_TRUNK",("J_GND_BOUNDARY","2"))
for forbidden in ("CHASSIS","PE","PROTECTIVE_EARTH"):
    if forbidden in nets:
        raise SystemExit(f"FAIL: forbidden local bond net present: {forbidden}")
for ch in ("L","R"):
    if nets.get(f"T1_PRI_CT_{ch}") & nets.get("IGND_IN"):
        raise SystemExit(f"FAIL: primary series midpoint tied to IGND_IN ({ch})")
print(f"PASS: {len(nets)} named nets; LL1941 pin maps, source selection, load network, MM/RIAA interfaces and isolated ground boundary checked.")
