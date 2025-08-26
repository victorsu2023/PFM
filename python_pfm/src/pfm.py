"""Python driver for the phase-field model.

The structure of this script mirrors the Fortran ``PFM.f90`` programme.
"""

from __future__ import annotations

from .common_variables import SimulationState
from .pre_process import input_and_initialize
from .module_nucleation import nucleation_rex_alpha, nucleation_austenite
from .sparse import solver, timestep
from .util_func import t_profile


def main() -> None:
    state = SimulationState()

    # INITIALIZATION OF THE SIMULATION
    input_and_initialize(state)

    # NUCLEATION FOR FERRITE RECRYSTALLIZATION
    nucleation_rex_alpha(0)

    # SOLVE PHASE FIELD EQUATIONS WITH A TIME STEP OF DEL_T
    while state.time <= state.final_t:
        timestep(state)
        nucleation_austenite(state)
        solver(state)

        state.time += state.del_t
        t_profile(state)

        if abs(state.time - state.write_t * round(state.time / state.write_t)) <= state.del_t / 2:
            print(f"time={state.time:5.2f} s, T={state.temperature:6.2f} K")

    print("SIMULATION COMPLETED")


if __name__ == "__main__":
    main()
