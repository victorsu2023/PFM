"""Simplified nucleation routines.

This mirrors the structure of the Fortran ``MODULE_NUCLEATION``
module.  The physics is omitted but the interfaces are preserved so
that other parts of the programme can interact with it.
"""

from .common_variables import SimulationState


def nucleation_rex_alpha(n: int) -> None:
    """Placeholder for ferrite recrystallisation nucleation."""
    # In the full model this would create new nuclei.  Here we simply
    # accept the call to preserve the execution flow.
    return


def nucleation_austenite(state: SimulationState) -> None:
    """Placeholder for austenite nucleation."""
    # The detailed implementation depends on temperature and stored
    # energy fields.  The Python prototype keeps the hook for future
    # development.
    return
