"""Reproduce every result of the paper in one run.

Usage: python run_all.py           all six seeds (about 3 minutes on a laptop)
       python run_all.py --quick   the main seed only (about 30 seconds)
Outputs go to results/: experiment.json, faults.csv, cases.json, paper_numbers.json, figures/."""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable
QUICK = "--quick" in sys.argv
SEEDS = ["42"] if QUICK else ["42", "0", "1", "2", "3", "4"]
RES = os.path.join(HERE, "results")


def run(args):
    print("\n$ " + " ".join(os.path.basename(a) if a == PY else a for a in args), flush=True)
    subprocess.run(args, check=True, cwd=HERE)


run([PY, os.path.join("tests", "test_tdebt.py")])                                   # unit tests
run([PY, "case_studies.py", os.path.join(RES, "cases.json")])                       # Section 4, Table 3
run([PY, "run_experiment.py", os.path.join("data", "noaa_first_1000.csv"), RES] + SEEDS)  # Section 5
run([PY, "paper_numbers.py", RES])                                                  # every number of Section 5
run([PY, "make_figures.py", RES, os.path.join(RES, "figures")])                     # Figure 2
print("\nDone. Results are in", RES)
