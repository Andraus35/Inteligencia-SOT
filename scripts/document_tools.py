"""Preflight of the system executables required by document checks; no installer."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess

TOOLS = {
    "pdftotext": ("/usr/bin/pdftotext", "-v"),
    "pdftoppm": ("/usr/bin/pdftoppm", "-v"),
    "tesseract": ("/usr/bin/tesseract", "--version"),
    "pandoc": ("/usr/bin/pandoc", "--version"),
}
DATA = {
    "tesseract_eng": "/usr/share/tesseract-ocr/5/tessdata/eng.traineddata",
    "dejavu_font": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
}


def check():
    records, errors = {}, []
    for name, (value, flag) in TOOLS.items():
        path = Path(value)
        if not path.is_file() or not os.access(path, os.X_OK):
            errors.append("Missing required executable: " + value)
            continue
        try:
            result = subprocess.run([value, flag], capture_output=True, timeout=15, check=True)
            version = (result.stdout or result.stderr).decode(errors="replace").splitlines()[0]
            with path.open("rb") as stream:
                fingerprint = hashlib.file_digest(stream, "sha256").hexdigest()
            records[name] = {"path": value, "sha256": fingerprint, "version": version}
        except (OSError, subprocess.SubprocessError, IndexError) as error:
            errors.append(name + ": " + str(error))
    for name, value in DATA.items():
        path = Path(value)
        if not path.is_file():
            errors.append("Missing required document data: " + value)
            continue
        with path.open("rb") as stream:
            records[name] = {
                "path": value,
                "sha256": hashlib.file_digest(stream, "sha256").hexdigest(),
            }
    return {
        "schema": "document-tool-preflight-v1",
        "passed": not errors,
        "records": records,
        "errors": errors,
        "limits": "Installed tools and hashes, not OCR accuracy or translation approval.",
    }


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    report = check()
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
