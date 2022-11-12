#!/bin/bash

#SBATCH -p SPR+DDR
#SBATCH -t 00:30:00
#SBATCH -N 1           # Number of nodes.
#SBATCH -J lammps
#SBATCH -o apps/lammps/slurm_results/lammps.out

echo "Run as ./run.sh [n_mpi]"
echo "n_mpi: optional number of MPI ranks (default: 1), currently only powers of 2 supported"
echo "Problem size per MPI rank is fixed to 65536 atoms."
echo "For multi-node tests, you will need to modify the script to enforce correct PPN and pinning"

function is_power_of_two () {
    declare -i n=$1
    (( n > 0 && (n & (n - 1)) == 0 ))
}

pushd () {
    command pushd "$@" > /dev/null
}

popd () {
    command popd "$@" > /dev/null
}

if [ ! -f apps/lammps/source_code/src/lmp_intel_ocl ]; then
    echo "ERROR: EXECUTABLE NOT FOUND! FIRST RUN ./build.sh"
    exit 1
fi

x=2
y=1
z=1
n_mpi=1
if (($# == 1)); then
    if is_power_of_two "$1"; then
        n_mpi=$1
        t=0
        for ((nr = $1; nr > 1; nr=nr/2)); do
            if ((t%3 == 0)); then
                y=$((y*2))
            elif ((t%3 == 1)); then
                z=$((z*2))
            else
                x=$((x*2))
            fi
            t=$((t+1))
        done
    else
        echo "Specified n_mpi="$1" is not a power of 2, exiting..."
        exit 1
    fi
fi
echo "Running a "$n_mpi" rank test"

export OMP_NUM_THREADS=2
export KMP_HW_SUBSET=2t
export KMP_AFFINITY=compact,granularity=fine
export I_MPI_PIN_DOMAIN=2:compact
export I_MPI_PIN_ORDER=compact
export KMP_BLOCKTIME=1000s
export I_MPI_DEBUG=+4

pushd apps/lammps/source_code/src/INTEL/TEST/
LOG=lammps_lc_log_`date '+%Y-%m-%d-%H-%M-%S'`
echo
LD_LIBRARY_PATH=/nfs/site/home/sushmaye/provecho_endvr/apps/lammps/lib mpirun -np $n_mpi /nfs/site/home/sushmaye/provecho_endvr/apps/lammps/source_code/src/lmp_intel_ocl -in in.intel.lc -log none -v N off -v x $x -v y $y -v z $z -v m 0.25 \
                                      -pk intel 0 omp 2 -sf intel | tee $LOG
echo
echo "Log saved in apps/lammps/source_code/src/INTEL/TEST/"$LOG
grep "Performance" $LOG | tail -1
echo
popd