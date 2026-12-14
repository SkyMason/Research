# Scripts

Offline checks for the notes. Python 3 with sympy, numpy, and mpmath. No network access.

## Setup

    python3 -m venv .venv
    . .venv/bin/activate
    pip install sympy numpy mpmath

Tested with sympy 1.14.0, numpy 2.5.5, mpmath 1.3.0.

## Run

    python c1_maxwell_s3.py   # C1: Maxwell equations, null condition, frequency, I* invariance, p.2 numbers, stress tensor
    python c4_friedmann.py    # C4: continuity and Friedmann equations for p = w u, the paper's bounce solution
    python c6_cmb_zeta.py     # C6: zeta-zero ratio against Fixsen (2009), unit dependence, look-elsewhere count
    python c3_mass_table.py   # C3: reproduce the p.2 mass table, count free picks, menu look-elsewhere test

c1_maxwell_s3.py takes about one minute (symbolic simplification). The others take a few seconds.

## Recorded outputs

The outputs/ folder holds the output of each script from the run used for the notes (2026-12-13).

## Notes on method

- c1 uses Hopf coordinates q = cos(chi) e^{i theta} + sin(chi) e^{i phi} j on the round S^3 of radius R, the chart on the paper's p.2. The frame X_a = q e_a / R is right multiplication by i, j, k. The curl is computed as (1/sqrt g) eps^{ijk} d_j V_k in the orientation of the frame (X1, X2, X3), which is opposite to the coordinate orientation (chi, theta, phi).
- c3 holds x values transcribed from the paper's p.2 table. The check that they are right is that the script reproduces every printed E(x).
- c3's look-elsewhere test uses fake masses equal to each real comparison mass times a random factor in [0.95, 1.05] (fixed seed), so the fake set covers the same energy range.
