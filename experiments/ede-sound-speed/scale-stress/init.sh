#!/usr/bin/env bash
set -euo pipefail
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python prepare_solver.py
(cd ..; python fetchdata.py; python pr4fetch.py)
ln -sfn ../data data
ln -sfn ../points.json points.json
# Generate the same zero-shear calibration spectra in the new solver.
python -c 'from engine import *; import runpy; runpy.run_path("../calibrate.py",run_name="__main__")'
python engine.py
