"""Check the KiCad ERC, PCB DRC and parity, project wiring, BOM and footprint pad numbers (Python 3.9+)."""
from collections import defaultdict
from pathlib import Path
import argparse
import csv
import os
import re
import subprocess
import tempfile
from xml.etree import ElementTree as ET

BASE = Path(__file__).resolve().parent
SCH = BASE / "TT07-Clock.kicad_sch"


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def wiring(xml):
    nodes = {}
    for net in xml.findall("nets/net"):
        name = net.get("name").split("/")[-1]
        for pt in net.findall("node"):
            key = pt.get("ref") + "." + pt.get("pin")
            check(key not in nodes, f"Duplicate pin {key}")
            nodes[key] = name

    def expect(net, *pins):
        for key in pins:
            check(nodes.get(key) == net, f"{key} should be on {net}, got {nodes.get(key)}")

    def device(ref, nets):
        for number, name in enumerate(nets.split(), 1):
            key = f"{ref}.{number}"
            if name == "-":
                check(nodes[key].startswith("unconnected-"), f"{key} must be NC")
            else:
                expect(name, key)

    # Physical order from the TT07 breakout U1, not the carrier header.
    device("U1", """
        GND SEG_B SEG_C SEG_D SEG_E SEG_F SEG_G COLON
        VIO GND - - - - - -
        VIO VCORE - GND MASTER_N ENABLE GND INCREMENT
        SELECT_N GND GND GND GND VIO MODE_N ADD_N
        GND GND GND GND GND GND GND VIO
        - - - - - - VIO GND
        VCORE CLK32 RUN_N GND DIG_0_N DIG_1_N DIG_2_N GND
        DIG_3_N - - - - SEG_A VCORE VIO GND
    """)
    device("U2", "TPI_DAT GND TPI_CLK AVR_EN AVR_V TPI_RST")
    device("U3", "- DELAY GND RUN_N +3V3")
    device("Y1", "XO_OE GND CLK32 +3V3")
    for i, path in enumerate(("+3V3 AVR_V", "TPI_DAT SELECT_N", "TPI_CLK INCREMENT",
                              "AVR_EN ENABLE", "AVR_V TPI_RST", "ENABLE GND", "ENABLE DELAY"), 1):
        device(f"R{i}", path)
    device("C2", "DELAY GND")
    device("R20", "+3V3 VIO")
    device("R21", "REG18 VCORE")
    for i, pin in enumerate((11, 7, 4, 2, 1, 10, 5)):
        segment = chr(65 + i)
        device(f"R{22+i}", f"SEG_{segment} LED_{segment}")
        expect(f"LED_{segment}", f"DS1.{pin}")
    for i, cathode in enumerate(("DS1.6", "DS1.8", "DS1.9", "DS1.12")):
        device(f"Q{i+4}", f"GND DIG_{i}_N K{i} GND GATE{i} GATE{i}")
        device(f"R{31+2*i}", f"+3V3 DIG_{i}_N")
        device(f"R{32+2*i}", f"GATE{i} +3V3")
        expect(f"K{i}", cathode)
    device("R29", "COLON LED_COLON")
    expect("LED_COLON", "DS1.3")
    check({key.split(".")[0] for key in nodes if key.startswith("DS")} == {"DS1"},
          "Exactly one 4-digit module is required")
    check(not any(k.startswith(("D5.", "D6.", "R30.")) for k in nodes), "External colon still present")
    expect("USB", "J1.A4", "J1.A9", "J1.B4", "J1.B9", "F1.1")
    expect("GND", "J1.A1", "J1.A12", "J1.B1", "J1.B12", "J1.S1", "R12.2", "R13.2")
    expect("CC1", "J1.A5", "R12.1")
    expect("CC2", "J1.B5", "R13.1")
    device("U4", "VIN5 GND VIN5 SLEW - VUSB")
    device("U5", "CHG GND PACK_P VUSB ISET")
    device("R15", "ISET GND")
    device("Q1", "VUSB SYS PACK_P")
    device("D4", "SYS VUSB")
    device("J2", "CELL_N PACK_P")
    check(not any(key.startswith("BT1.") for key in nodes), "BT1 is mounted separately and plugs into J2")
    device("R16", "PACK_P B_SENSE")
    device("C10", "B_SENSE CELL_N")
    device("R17", "GND ISENSE")
    device("R19", "SYS V_MON")
    device("C11", "V_MON GND")
    for i, net in enumerate("AVR_V TPI_RST TPI_DAT TPI_CLK GND CLK32 CHG SYS VIO VCORE".split(), 1):
        device(f"TP{i}", net)
    check("TP11.1" not in nodes, "Legacy battery probe must not sit below J2")
    device("U6", "OD ISENSE OC - B_SENSE CELL_N")
    device("Q2", "OD CELL_N MID_D")
    device("Q3", "OC SENSE_R MID_D")
    device("R18", "SENSE_R GND")
    device("U7", "GND PWR_OK V_MON")
    device("U8", "+3V3 LX2 GND LX1 SYS PWR_OK GND SYS GND +3V3 GND")
    device("L1", "LX1 LX2")
    device("U9", "+3V3 GND +3V3 - REG18")
    return nodes


def inventory(xml, nodes, libraries):
    with (BASE / "BOM.csv").open(encoding="utf-8-sig", newline="") as f:
        listed = {}
        for row in csv.DictReader(f):
            refs = row["References"].split()
            check(len(refs) == int(row["Qty"]), str(row))
            for ref in refs:
                check(ref not in listed, f"Duplicate {ref} in BOM")
                listed[ref] = row
    pads = defaultdict(set)
    for key in nodes:
        ref, pin = key.split(".")
        pads[ref].add(pin)
    for ref, mpn in {"BT1": "ASR00011", "J2": "BM02B-SRSS-TB(LF)(SN)",
                     "R15": "0402WGF3902TCE", "R18": "FRC0603F3R00TS"}.items():
        check(listed[ref]["MPN"] == mpn, f"{ref} changed, review battery limits and mating")
    pending = []
    comps = xml.findall("components/comp")
    for comp in comps:
        ref = comp.get("ref")
        fp = comp.findtext("footprint", "")
        if not ref.startswith("TP"):
            row = listed.pop(ref)
            fields = {v.get("name"): v.text or "" for v in comp.findall("fields/field")}
            for k in ["LCSC", "MPN"]:
                check(row[k] == fields.get(k, ""), f"{ref} {k} differs from BOM")
            check(fp == row["Footprint"] and comp.findtext("value") == row["Value"], ref)
        if not fp:
            pending.append(ref)
            continue
        lib, part = fp.split(":")
        path = (BASE if lib == "Clock" else libraries) / (lib + ".pretty") / (part + ".kicad_mod")
        ids = set(re.findall(r'\(pad\s+"([^"]+)"', path.read_text()))
        check(pads[ref] == ids, f"{ref} pad mismatch {pads[ref] ^ ids}")
    check(not listed, f"Extra BOM entries {listed}")
    check(not pending, f"Missing footprint {pending}")
    print(f"{len(comps)} symbols, {len(nodes)} pins, BOM and net checks passed.")
    print(f"Pad numbers checked on {len(comps)-len(pending)} symbols. Unassigned: {pending}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--footprints", type=Path, default=os.getenv("KICAD9_FOOTPRINT_DIR", "/usr/share/kicad/footprints"))
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as d:
        report = Path(d) / "erc.txt"
        netlist = Path(d) / "board.xml"
        try:
            subprocess.run(["kicad-cli", "sch", "erc", "--exit-code-violations", "-o", report, SCH], check=True)
        finally:
            if report.exists():
                print(report.read_text())
        subprocess.run(["kicad-cli", "sch", "export", "netlist", "--format", "kicadxml", "-o", netlist, SCH], check=True)
        xml = ET.parse(netlist)
        inventory(xml, wiring(xml), args.footprints)
        drc = Path(d) / "drc.rpt"
        try:
            subprocess.run([
                "kicad-cli", "pcb", "drc", "--all-track-errors", "--schematic-parity",
                "--exit-code-violations", "-o", drc, BASE / "TT07-Clock.kicad_pcb",
            ], check=True)
        finally:
            if drc.exists():
                print(drc.read_text())


if __name__ == "__main__":
    main()
