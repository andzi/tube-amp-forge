#!/usr/bin/env python3
"""Static inventory of SPICE model files; does not execute or electrically validate them."""
from __future__ import annotations
import argparse, hashlib, json, re, sys
from dataclasses import asdict, dataclass, field
from pathlib import Path

SUFFIXES={".cir",".lib",".mod",".model",".sp",".spi",".spice",".sub"}
SUB=re.compile(r"^\.subckt\s+(\S+)(.*)$",re.I)
ENDS=re.compile(r"^\.ends(?:\s+(\S+))?\s*$",re.I)
MODEL=re.compile(r"^\.model\s+(\S+)\s+(\S+)",re.I)
INCLUDE=re.compile(r"""^\.(?:include|inc|lib)\s+['"]?([^\s'"]+)""",re.I)
PARAM=re.compile(r"(?:^|\s)(?:params|param):\s*(.*)$",re.I)

@dataclass
class Diagnostic:
    severity:str
    code:str
    message:str
    line:int|None=None

@dataclass
class Declaration:
    name:str
    kind:str
    pins:list[str]=field(default_factory=list)
    parameters:list[str]=field(default_factory=list)
    line:int=0

@dataclass
class ModelFile:
    path:str
    sha256:str
    size_bytes:int
    subcircuits:list[Declaration]=field(default_factory=list)
    models:list[Declaration]=field(default_factory=list)
    includes:list[str]=field(default_factory=list)
    diagnostics:list[Diagnostic]=field(default_factory=list)

def logical_lines(text):
    pending=None
    start=0
    for number,raw in enumerate(text.splitlines(),1):
        stripped=raw.strip()
        if not stripped or stripped.startswith(("*",";")):
            continue
        line=raw.split("$",1)[0].rstrip()
        if not line.strip():
            continue
        if line.lstrip().startswith("+"):
            continuation=line.lstrip()[1:].strip()
            if pending is None:
                yield number,"+"+continuation
            else:
                pending+=" "+continuation
            continue
        if pending is not None:
            yield start,pending
        pending=line.strip()
        start=number
    if pending is not None:
        yield start,pending

def parse_file(path,root):
    raw=path.read_bytes()
    item=ModelFile(path.relative_to(root).as_posix(),hashlib.sha256(raw).hexdigest(),len(raw))
    try:
        text=raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        text=raw.decode("latin-1")
        item.diagnostics.append(Diagnostic("warning","NON_UTF8_ENCODING","Decoded as Latin-1 for inventory only."))
    active=None
    for number,line in logical_lines(text):
        m=SUB.match(line)
        if m:
            if active is not None:
                item.diagnostics.append(Diagnostic("error","NESTED_SUBCKT",f"New subcircuit before .ENDS for {active.name}.",number))
            tail=m.group(2).strip()
            pm=PARAM.search(tail)
            before=tail[:pm.start()].strip() if pm else tail
            params=re.split(r"\s+",pm.group(1).strip()) if pm and pm.group(1).strip() else []
            pins=[x for x in re.split(r"\s+",before) if x]
            active=Declaration(m.group(1),"subckt",pins,params,number)
            item.subcircuits.append(active)
            continue
        m=ENDS.match(line)
        if m:
            if active is None:
                item.diagnostics.append(Diagnostic("error","ORPHAN_ENDS",".ENDS without active .SUBCKT.",number))
            else:
                closing=m.group(1)
                if closing and closing.casefold()!=active.name.casefold():
                    item.diagnostics.append(Diagnostic("error","ENDS_NAME_MISMATCH",f".ENDS names {closing}; active subcircuit is {active.name}.",number))
                active=None
            continue
        m=MODEL.match(line)
        if m:
            item.models.append(Declaration(m.group(1),"model",[m.group(2)],[],number))
            continue
        m=INCLUDE.match(line)
        if m:
            item.includes.append(m.group(1))
    if active is not None:
        item.diagnostics.append(Diagnostic("error","MISSING_ENDS",f"Subcircuit {active.name} has no matching .ENDS.",active.line))
    return item

def inventory(directory):
    root=directory.resolve()
    if not root.is_dir():
        raise ValueError(f"Not a model directory: {root}")
    paths=sorted((p for p in root.rglob("*") if p.is_file() and p.suffix.casefold() in SUFFIXES),key=lambda p:p.as_posix().casefold())
    files=[parse_file(p,root) for p in paths]
    declarations={}
    for f in files:
        for d in f.subcircuits+f.models:
            declarations.setdefault((d.kind,d.name.casefold()),[]).append((f,d))
    for (kind,_),occurrences in declarations.items():
        if len(occurrences)>1:
            locations=", ".join(f"{f.path}:{d.line}" for f,d in occurrences)
            for f,d in occurrences:
                f.diagnostics.append(Diagnostic("error","DUPLICATE_DECLARATION",f"Duplicate {kind} name {d.name!r}; occurrences: {locations}.",d.line))
    for f in files:
        source=root/f.path
        for inc in f.includes:
            candidate=Path(inc)
            if not any(p.is_file() for p in (source.parent/candidate,root/candidate)):
                f.diagnostics.append(Diagnostic("warning","UNRESOLVED_INCLUDE",f"Include {inc!r} not found relative to source or model root."))
    diagnostics=[d for f in files for d in f.diagnostics]
    return {"schema_version":1,"tool":"tube-amp-forge-spice-model-manager","scope":"static inventory only; no SPICE execution or electrical validation","root":".","summary":{"files_scanned":len(files),"subcircuits_found":sum(len(f.subcircuits) for f in files),"models_found":sum(len(f.models) for f in files),"errors":sum(d.severity=="error" for d in diagnostics),"warnings":sum(d.severity=="warning" for d in diagnostics)},"files":[asdict(f) for f in files]}

def markdown(report):
    s=report["summary"]
    lines=["# SPICE Model Inventory","","Static inventory only; this report does not execute SPICE or validate electrical accuracy.","","## Summary","",f"- Files scanned: {s['files_scanned']}",f"- Subcircuits: {s['subcircuits_found']}",f"- Primitive models: {s['models_found']}",f"- Errors: {s['errors']}",f"- Warnings: {s['warnings']}","","## Files",""]
    for f in report["files"]:
        lines += [f"### {f['path']}","",f"- SHA-256: {f['sha256']}",f"- Size: {f['size_bytes']} bytes"]
        if f["subcircuits"]:
            lines += ["","Subcircuits:"]+[f"- {d['name']} — pins: {', '.join(d['pins']) or '(not parsed)'}; line {d['line']}" for d in f["subcircuits"]]
        if f["models"]:
            lines += ["","Primitive models:"]+[f"- {d['name']} — type {d['pins'][0]}; line {d['line']}" for d in f["models"]]
        if f["includes"]:
            lines += ["","Includes:"]+[f"- {x}" for x in f["includes"]]
        if f["diagnostics"]:
            lines += ["","Diagnostics:"]+[f"- {d['severity'].upper()} {d['code']} (line {d['line']}): {d['message']}" for d in f["diagnostics"]]
        lines.append("")
    return "\n".join(lines).rstrip()+"\n"

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("model_dir",type=Path)
    p.add_argument("--json-out",type=Path)
    p.add_argument("--markdown-out",type=Path)
    p.add_argument("--strict",action="store_true",help="Exit 1 when structural errors are found")
    a=p.parse_args(argv)
    try:
        report=inventory(a.model_dir)
    except (OSError,ValueError) as exc:
        print(f"error: {exc}",file=sys.stderr)
        return 2
    output=json.dumps(report,indent=2,sort_keys=True)+"\n"
    if a.json_out:
        a.json_out.parent.mkdir(parents=True,exist_ok=True)
        a.json_out.write_text(output,encoding="utf-8")
    else:
        print(output,end="")
    if a.markdown_out:
        a.markdown_out.parent.mkdir(parents=True,exist_ok=True)
        a.markdown_out.write_text(markdown(report),encoding="utf-8")
    return 1 if a.strict and report["summary"]["errors"] else 0

if __name__=="__main__":
    raise SystemExit(main())
