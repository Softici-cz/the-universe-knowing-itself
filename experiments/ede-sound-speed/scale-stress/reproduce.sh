#!/usr/bin/env bash
# From the scale-stress folder of a clean checkout, after installing requirements.txt.
set -euo pipefail
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export EDE_WORKERS="${EDE_WORKERS:-6}"
mkdir -p tmp/pdf output/pdf
export TMPDIR="$PWD/tmp"
bash init.sh
python gravity.py
python integrator.py screen 121 221
python integrator.py main 121 221
python focus.py local_398_128 box_457_128
python posterior.py final
modes=(pair free high box)
python profiles.py sketch "${modes[@]}"
python profiles.py warm "${modes[@]}"
python refine.py "${modes[@]}"
python validate.py watch "${modes[@]}"
python first_pass.py
python alternate.py pair:lift pair:polish free:other free:polish pair:opposite high:polish box:polish
python release.py
python transfer.py
python matched.py lift_both_pair
python confirm.py
python unbound.py
python boundary.py
python validate.py merge
EDE_WORKERS=1 python validate.py hold
python matter.py final
python audit.py
python report.py
python note.py
