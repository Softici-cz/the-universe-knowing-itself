#!/usr/bin/env bash
# Run from the experiment folder in a fresh virtual environment. See README.md.
set -euo pipefail
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export EDE_WORKERS="${EDE_WORKERS:-6}"
python prepare_solver.py
python fetchdata.py
python pr4fetch.py
python controls.py
python calibrate.py
groups=(v_113_256 c_157_256 v_213_256 v_313_256)
python sample.py screen "${groups[@]}"
python sample.py fit "${groups[@]}"
python seeds.py
primary=(v_pair_a v_free_a v_high_a v_box_warm c_pair_a c_box_warm)
additional=(v_pair_s1 v_pair_more v_pair_edge v_free_s1 v_high_s0 v_box_s0 w_pair_wide)
python baseline.py
python optim.py "${primary[@]}"
python polish.py "${additional[@]}"
python finish.py l_free c_free c_high l_pair_a l_high_a l_box_warm "${primary[@]}" "${additional[@]}"
python focal.py local_532_128 local_741_128 box_785_128
python summarize.py final
python descheck.py
python act.py
python traces.py
python audit.py
python report.py
python note.py
