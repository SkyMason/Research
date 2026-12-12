"""Verify the pinned Lean sources and logs. --mathlib also replays the proofs."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[1]
LEAN_REVISION = "611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9"
MATHLIB_REVISION = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
MANIFEST_SHA = "11887e45895bc6c521059db7957e78e9fd7aec1884e8c931db4a42be6c1af9b5"
CORNER = (
    "infinite_window", "Rows.Tests.transfer", "infinite_integrated_window",
    "Rows.Resolves.trial_bound", "infinite_of_trial", "infinite_above_some_threshold",
    "finite_iff_trivial",
)
TILT = (
    "AreaTilt.Column.moments_force_zero", "AreaTilt.Tilt.no_eigenvector",
    "AreaTilt.Tilt.infinite_if_nonzero", "AreaTilt.Moments.factored",
    "AreaTilt.Moments.no_eigenvector", "AreaTilt.Moments.infinite_if_nonzero",
)
SHIFTS = (
    "Shifts.separated", "Shifts.vanishes", "Shifts.countable_visible",
    "Shifts.large_window", "Shifts.infinite_window",
)
COLUMNS = (
    "Column.harmonic_blocks", "Column.no_column", "Column.no_reflected_columns",
    "Column.no_odd_row", "Column.no_constant_row",
)
PROOFS = (
    ("CornerSymmetry.lean", "lean-corner.txt",
     "b6be3937b0b96012c962e2d014b2b24122a8279077fc978aed9768b28fa72daf", CORNER),
    ("AreaTilt.lean", "lean-tilt.txt",
     "9b0f8a65824acb90ac4ab023bda5f09d7ddb767d10f84547172da5292cae5abf", TILT),
    ("ShiftWindows.lean", "lean-shifts.txt",
     "b0957f2babc091f5a083c7ad06559b0881ff855c078f69ba04460d688158a0aa", SHIFTS),
    ("ColumnTest.lean", "lean-columns.txt",
     "b79994036cd20e3d9a90db8ec6cb5488042a20a85a24aae5fbe77901236f89e7", COLUMNS),
)


def require(ok: bool, message: str) -> None:
    if not ok:
        raise SystemExit(message)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify(mathlib: Path | None) -> None:
    replay = []
    for source, log, expected, names in PROOFS:
        proof = ROOT / "formal" / source
        require(digest(proof) == expected, f"Unexpected Lean digest for {source}")
        lines = [f"'GravitationalClock.{name}' depends on axioms: [propext, Classical.choice, Quot.sound]"
                 for name in names]
        require((ROOT / "results" / log).read_text(encoding="utf-8").splitlines() == lines,
                f"Unexpected recorded axiom report for {source}")
        replay.append((proof, lines))
    if mathlib is None:
        print(f"PASS  {len(PROOFS)} Lean source digests and recorded axiom reports (no compiler invoked)")
        return

    def run(*args: str) -> str:
        return subprocess.check_output(args, cwd=mathlib, text=True, encoding="utf-8")

    require(run("git", "rev-parse", "HEAD").strip() == MATHLIB_REVISION, "Wrong mathlib revision")
    require(digest(mathlib / "lake-manifest.json") == MANIFEST_SHA, "Wrong Lake manifest")
    version = run("lake", "env", "lean", "--version")
    require(LEAN_REVISION in version and "4.36.0" in version, "Wrong Lean version")
    for proof, lines in replay:
        result = run("lake", "env", "lean", "-DwarningAsError=true", str(proof))
        require(result.splitlines() == lines, f"New axiom report differs for {proof.name}")
        print(f"PASS  Lean 4.36.0 accepted {proof.name} and reproduced all {len(lines)} axiom reports")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mathlib", type=Path, help="prepared, trusted mathlib4 checkout")
    verify(parser.parse_args().mathlib)
