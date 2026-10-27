#!/usr/bin/env bash
set -euo pipefail
source /home/sgusev/miniconda3/etc/profile.d/conda.sh
conda activate /home/sgusev/minlp-bench-data/conda/scip-deps
cmake -S /home/sgusev/worktrees/minlp-scip-count-frontier -B /home/sgusev/work/minlp-campaign/count-frontier/scip/build -DCMAKE_BUILD_TYPE=Release -DSOPLEX_DIR=/home/sgusev/minlp-bench-data/builds/soplex/a00610534e044f35aa298059eb963312336c4c9c-da0a8e875783/lib/cmake/soplex -DIPOPT=ON -DIPOPT_DIR=/home/sgusev/minlp-bench-data/conda/scip-deps -DPAPILO=ON -DPAPILO_DIR=/home/sgusev/minlp-bench-data/builds/papilo/3f1ba692ee0adf94f7da7fafb8c86cc829adaf79-2b556c5b7124/lib/cmake/papilo -DZIMPL=OFF -DGMP=OFF -DMPFR=OFF -DREADLINE=OFF -DTPI=none -DCRITERION_DIR=/home/sgusev/build-scip/round0-fixes/criterion-dl/criterion-2.4.2
cmake --build /home/sgusev/work/minlp-campaign/count-frontier/scip/build --target scip -j2
