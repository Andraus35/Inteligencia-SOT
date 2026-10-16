#!/usr/bin/env python3
"""Reassemble verified packages into a NEW output directory; never extract/execute."""
from pathlib import Path
from hashlib import sha256
import argparse,json

def name(value):
    if not isinstance(value,str) or not value or value in {".",".."} or "/" in value or "\\" in value:
        raise ValueError("Unsafe package name")
    return value

def digest(p):
    h=sha256()
    with p.open("rb") as f:
        for b in iter(lambda:f.read(1048576),b""):h.update(b)
    return h.hexdigest()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",required=True,type=Path)
    args=parser.parse_args()
    source=Path(__file__).resolve().parent
    records=json.loads((source/"partes.json").read_text())["files"]
    seen=set()
    for rec in records:
        n=name(rec["file"])
        if n in seen:raise ValueError("Duplicate package")
        seen.add(n)
        if not rec["parts"]:raise ValueError("Empty package parts")
        used=set()
        for part in rec["parts"]:
            pn=name(part["file"])
            if pn in used:raise ValueError("Duplicate package part")
            used.add(pn)
            p=source/pn
            if p.is_symlink() or not p.is_file() or p.stat().st_size!=part["bytes"] or digest(p)!=part["sha256"]:
                raise ValueError("Part mismatch: "+pn)
    args.output.mkdir(parents=True,exist_ok=False)
    for rec in records:
        out=args.output/name(rec["file"])
        with out.open("xb") as target:
            for part in rec["parts"]:
                with (source/name(part["file"])).open("rb") as src:
                    for b in iter(lambda:src.read(1048576),b""):target.write(b)
        if out.stat().st_size!=rec["bytes"] or digest(out)!=rec["sha256"]:
            raise ValueError("Reassembled package mismatch: "+rec["file"])
        print("OK",rec["file"],rec["sha256"])
    print("Packages verified. Read RESTAURAR.md; extract only into NEW staging and preserve existing checkout files.")

if __name__=="__main__":main()
