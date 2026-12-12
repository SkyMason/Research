"""Run the offline controls. Never fetches a source or imports code from the network."""
from __future__ import annotations

import math
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
SUITE = ("verify", "check_filters", "check_gluing", "check_detectors", "check_saddle", "check_angular",
         "sources", "check_quadrature", "check_sine", "check_squeeze", "check_profile", "check_formal",
         "check_rigidity", "check_pulses", "check_angular_pair", "check_tilt",
         "check_normal", "check_symbols", "check_paired", "check_histories", "check_midpoint")
SNAPSHOTS = {"check_gluing": "gluing.txt", "check_detectors": "detectors.txt"}


def compare_line(observed: str, expected: str) -> bool:
    """Permit platform math libraries to differ in the last printed digit."""
    if observed == expected:
        return True
    actual, reference = observed.split(), expected.split()
    if len(actual) != len(reference):
        return False
    for a, b in zip(actual, reference):
        if a == b:
            continue
        if "." not in b or len(b.rsplit(".", 1)[-1]) < 5:
            return False
        try:
            tol = 1.1 * 10**(-len(b.rsplit(".", 1)[-1]))
            if not math.isclose(float(a), float(b), abs_tol=tol, rel_tol=0):
                return False
        except ValueError:
            return False
    return True


def run_one(name: str) -> None:
    program = ROOT / "checks" / (name + ".py")
    command = [sys.executable, "-I", "-B", str(program)]
    proc = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    if proc.stderr:
        print(proc.stderr, file=sys.stderr)
    if proc.returncode:
        print(proc.stdout)
        raise SystemExit(f"Failed {name} with status {proc.returncode}")
    if name in SNAPSHOTS:
        snapshot = ROOT / "results" / SNAPSHOTS[name]
        expected = snapshot.read_text(encoding="utf-8").splitlines()
        observed = proc.stdout.splitlines()
        if len(observed) != len(expected):
            raise SystemExit(f"Unexpected line count in {name}")
        for i, (actual, correct) in enumerate(zip(observed, expected), 1):
            if not compare_line(actual, correct):
                raise SystemExit(f"{name} line {i} differed\n{actual}\n{correct}")
        print(f"PASS  {name} matched {len(expected)} reference lines")
    else:
        print(proc.stdout, end="")


if __name__ == "__main__":
    for check in SUITE:
        run_one(check)
    print(f"PASS  all {len(SUITE)} offline programs")
