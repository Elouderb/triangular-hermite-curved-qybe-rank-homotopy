#!/usr/bin/env python3
"""Run all deterministic Python verification suites bundled with this paper."""
import os
import subprocess
import sys
import time

SCRIPTS = ['verify_holonomic_uniformizer_w1_effective_measure_foliation_5d.py', 'verify_generalized_uniformizer_measures_wright_curved_s_minus2_5d.py', 'verify_dagger_algebraic_kernels_cross_space_intertwiners_5d.py', 'verify_continuous_rank_homotopy_edge_kernel_systems_5d.py', 'verify_general_rank_homotopy_monodromy_solver_5d.py']

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    env = os.environ.copy()
    for var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        env.setdefault(var, "4")
    total_t0 = time.time()
    for name in SCRIPTS:
        path = os.path.join(here, name)
        print(f"\n=== Running {name} ===")
        t0 = time.time()
        res = subprocess.run([sys.executable, "-u", path], env=env)
        dt = time.time() - t0
        if res.returncode != 0:
            print(f"FAILED: {name} (exit={res.returncode}, {dt:.2f}s)")
            sys.exit(res.returncode)
        print(f"PASSED: {name} ({dt:.2f}s)")
    print(f"\nALL {len(SCRIPTS)} VERIFICATION SUITES PASSED in {time.time() - total_t0:.2f}s.")

if __name__ == "__main__":
    main()
