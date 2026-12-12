"""Read the public source manifest or verify specified publication bytes.

No third-party package build or archive extraction. --lean additionally typechecks
one pinned, inspected Lean file with the compiler you specify.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import tempfile
from urllib.request import Request, urlopen
from zipfile import ZipFile

RESULTS = Path(__file__).resolve().parents[1] / "results"
LEAN_ID = "10.5281/zenodo.24957502"
LEAN_HASH = "7af97ebb051e906d60c00fb0444438b1bc82ff4a2598f4761e8c3214f058de77"
QUERY = """
#print CausalDiamond.CausalDiamondBound
#check CausalDiamond.causal_diamond_tensor_bound
#print axioms CausalDiamond.causal_diamond_tensor_bound
"""


def require(ok, message):
    if not ok:
        raise ValueError(message)


def records():
    rows = json.loads((RESULTS / "sources.json").read_text(encoding="utf-8"))
    for row in rows:
        identifier = row["id"]
        name = PurePosixPath(row["file"])
        require(not name.is_absolute() and ".." not in name.parts, identifier)
        if identifier.startswith("10.5281/zenodo."):
            number = identifier.split(".")[-1]
            require(number.isdigit(), identifier)
            prefix = "https://zenodo.org/api/records/" + number + "/files/"
            require(row["url"].startswith(prefix) and row["url"].endswith("/content"), identifier)
        else:
            require(re.fullmatch(r"\d{4}\.\d{5}v\d+", identifier), identifier)
            require(row["url"] == "https://arxiv.org/pdf/" + identifier, identifier)
        require(0 < row["size"] < 10_000_000, identifier)
        require(re.fullmatch("[0-9a-f]{64}", row["sha256"]), identifier)
        if name.suffix == ".zip":
            require(row["member"] and re.fullmatch("[0-9a-f]{64}", row["member_sha256"]), identifier)
        else:
            require(name.suffix == ".pdf" and "member" not in row, identifier)
    for key in ("id", "file", "url"):
        require(len({r[key] for r in rows}) == len(rows), "Duplicate " + key)
    return rows


def load_source(row, local):
    if local:
        data = (local / row["file"]).read_bytes()
    else:
        req = Request(row["url"], headers={"User-Agent": "ClockSourceVerification/1.0"})
        with urlopen(req, timeout=60) as response:
            data = response.read(row["size"] + 1)
    identifier = row["id"]
    require(len(data) == row["size"], identifier + " size differs")
    require(hashlib.sha256(data).hexdigest() == row["sha256"], identifier + " hash differs")
    if "member" in row:
        with ZipFile(io.BytesIO(data)) as archive:
            data = archive.read(row["member"])
        require(hashlib.sha256(data).hexdigest() == row["member_sha256"], identifier + " member differs")
    return data


def inspect_lean(exe, data):
    require(hashlib.sha256(data).hexdigest() == LEAN_HASH, "Lean source differs")
    command = str(exe.resolve())
    with tempfile.TemporaryDirectory() as directory:
        src = Path(directory) / "Inspect.lean"
        src.write_bytes(data + QUERY.encode("utf-8"))

        def run(arg):
            return subprocess.run([command, arg], capture_output=True, check=True,
                                  text=True, cwd=directory, timeout=60).stdout

        version = run("--version")
        require("version 4.36.0," in version, "Use Lean 4.36.0")
        out = run(src.name)
    reference = (RESULTS / "lean-24957502.txt").read_text(encoding="utf-8")
    print(version + out, end="")
    require(out.split() == reference.partition("\n")[2].split(), "Theorem output changed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--fetch", action="store_true", help="check the public files over HTTPS")
    group.add_argument("--local", type=Path, help="check matching paths in a local source directory")
    parser.add_argument("--lean", type=Path, help="path to the Lean 4.36.0 compiler")
    parser.add_argument("ids", nargs="*", help="arXiv version, DOI or Zenodo record number")
    args = parser.parse_args()
    if args.lean and not (args.fetch or args.local):
        parser.error("select --local or --fetch along with --lean")
    all_rows = records()
    by_id = {r["id"]: r for r in all_rows}
    identifiers = [("10.5281/zenodo." + s if s.isdigit() else s) for s in args.ids]
    if args.lean and LEAN_ID not in identifiers:
        identifiers.append(LEAN_ID)
    if any(s not in by_id for s in identifiers):
        parser.error("unlisted source identifier")
    if not (args.fetch or args.local):
        if identifiers:
            for identifier in identifiers:
                print(json.dumps(by_id[identifier], indent=2))
        print(f"PASS  {len(all_rows)} distinct public sources in manifest (offline metadata only)")
        return
    for key in identifiers or by_id:
        data = load_source(by_id[key], args.local)
        print("Verified", key)
        if key == LEAN_ID and args.lean:
            inspect_lean(args.lean, data)


if __name__ == "__main__":
    main()
