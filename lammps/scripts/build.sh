#!/bin/bash
source apps/lammps/scripts/setupenv.sh
cd apps/lammps/source_code
cd src
make yes-asphere yes-class2 yes-kspace yes-manybody yes-misc yes-molecule
make yes-opt yes-replica yes-rigid yes-openmp yes-intel
make clean-intel_ocli
make intel_ocl -j
cd INTEL/TEST/
mpirun -np 24 ../../lmp_intel_ocl -in in.lc_generate_restart -log none
