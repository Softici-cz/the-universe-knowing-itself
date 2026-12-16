#!/usr/bin/env bash
# Start in a clean checkout of this directory after installing requirements.txt.
set -euo pipefail
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export X_WORKERS="${X_WORKERS:-4}"
mkdir -p tmp/pdf output/pdf
export TMPDIR="$PWD/tmp"
if [ -e anchor1_X.npz ] || [ -e profd_+0.000000000.npz ]; then
    echo "Intermediate fit states exist. Use a fresh checkout for a clean reproduction." >&2
    exit 1
fi
(cd .. && python fetchdata.py && python prepare_solver.py)
if [ ! -e data ]; then ln -s ../data data; fi
python build.py
python engine.py 2508 0
python engine.py 2508 2
python robust.py
python cache.py 1 X X_plus
python basefit.py
python second.py
python analytic.py
python profiles.py
python refine.py
python pair.py
python repeat.py
python target.py
python confirm.py
python validate.py
python report.py
