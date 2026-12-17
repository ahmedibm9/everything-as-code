#!/usr/bin/env python3
"""Basic read-only artifact integrity audit; no third-party dependencies."""
import argparse
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET
import zipfile


def audit(path):
    p = Path(path)
    result = {"path": str(p), "status": "fail", "checks": []}
    try:
        if not p.is_file():
            raise ValueError("missing or not a regular file")
        result["bytes"] = p.stat().st_size
        if not result["bytes"]:
            raise ValueError("empty file")
        sha = hashlib.sha256()
        with p.open("rb") as f:
            for block in iter(lambda: f.read(1024 * 1024), b""):
                sha.update(block)
        result["sha256"] = sha.hexdigest()
        result["checks"].extend(["exists", "nonempty", "sha256"])
        ext = p.suffix.lower()
        if ext == ".json":
            with p.open(encoding="utf-8-sig") as f:
                json.load(f)
            result["checks"].append("json_parse")
        elif ext in {".svg", ".xml"}:
            # Only parse trusted, local artifacts; do not use for untrusted XML.
            root = ET.parse(p).getroot()
            if ext == ".svg" and root.tag not in {"svg", "{http://www.w3.org/2000/svg}svg"}:
                raise ValueError("not an SVG root")
            result["checks"].append("xml_parse")
        elif ext in {".zip", ".docx", ".pptx", ".xlsx", ".3mf"}:
            with zipfile.ZipFile(p) as z:
                if not z.namelist():
                    raise ValueError("empty archive")
                if (bad := z.testzip()) is not None:
                    raise ValueError(f"bad archive member: {bad}")
            result["checks"].append("zip_crc")
        result["status"] = "pass"
    except Exception as e:
        result["error"] = str(e)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", help="Trusted local output files to check")
    args = parser.parse_args()
    results = [audit(p) for p in args.paths]
    print(json.dumps({"scope": "basic integrity only; not format-specific or visual validation", "results": results}, indent=2))
    return int(any(r["status"] != "pass" for r in results))


if __name__ == "__main__":
    raise SystemExit(main())
