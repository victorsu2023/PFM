"""Pre-processing utilities translated from ``PRE_PROCESS`` module."""

from .common_variables import SimulationState


def input_and_initialize(state: SimulationState) -> None:
    """Populate the simulation state with default values.

    In the original Fortran code this routine reads input files and
    constructs the initial microstructure.  For this Python prototype
    we simply initialise a few representative parameters and a thermal
    path so that the rest of the programme can run.
    """
    state.time = 0.0
    state.del_t = 1.0
    state.final_t = 10.0
    state.write_t = 2.0

    state.temperature0 = 900.0
    state.temperature = state.temperature0

    state.t_path = [
        (0.0, 900.0),
        (5.0, 800.0),
        (10.0, 700.0),
    ]
