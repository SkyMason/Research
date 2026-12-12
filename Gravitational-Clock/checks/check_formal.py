"""Verify the pinned Lean source and log. --mathlib also replays the proof."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[1]
PROOF = ROOT / "formal" / "CornerSymmetry.lean"
LOG = ROOT / "results" / "lean-corner.txt"
SOURCE_SHA = "b6be3937b0b96012c962e2d014b2b24122a8279077fc978aed9768b28fa72daf"
LEAN_REVISION = "611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9"
MATHLIB_REVISION = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
MANIFEST_SHA = "11887e45895bc6c521059db7957e78e9fd7aec1884e8c931db4a42be6c1af9b5"
THEOREMS = (
    "infinite_window", "Rows.Tests.transfer", "infinite_integrated_window",
    "Rows.Resolves.trial_bound", "infinite_of_trial", "infinite_above_some_threshold",
    "finite_iff_trivial",
)


def require(ok: bool, message: str) -> None:
    if not ok:
        raise SystemExit(message)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify(mathlib: Path | None) -> None:
    require(digest(PROOF) == SOURCE_SHA, "Unexpected Lean source digest")
    lines = [f"'GravitationalClock.{s}' depends on axioms: [propext, Classical.choice, Quot.sound]"
             for s in THEOREMS]
    require(LOG.read_text(encoding="utf-8").splitlines() == lines, "Unexpected recorded axiom report")
    if mathlib is None:
        print("PASS  Lean source digest and recorded axiom report (no compiler invoked)")
        return

    def run(*args: str) -> str:
        return subprocess.check_output(args, cwd=mathlib, text=True, encoding="utf-8")

    require(run("git", "rev-parse", "HEAD").strip() == MATHLIB_REVISION, "Wrong mathlib revision")
    require(digest(mathlib / "lake-manifest.json") == MANIFEST_SHA, "Wrong Lake manifest")
    version = run("lake", "env", "lean", "--version")
    require(LEAN_REVISION in version and "4.36.0" in version, "Wrong Lean version")
    result = run("lake", "env", "lean", "-DwarningAsError=true", str(PROOF))
    require(result.splitlines() == lines, "The newly generated axiom report differs")
    print(f"PASS  Lean 4.36.0 accepted the source and reproduced all {len(lines)} axiom reports")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mathlib", type=Path, help="prepared, trusted mathlib4 checkout")
    verify(parser.parse_args().mathlib)
