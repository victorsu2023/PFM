from dataclasses import dataclass, field
from typing import List, Tuple

@dataclass
class SimulationState:
    """Container for global simulation parameters and state variables.

    This mirrors the ``COMMON_VARIABLE`` module from the original
    Fortran implementation and stores values that are shared across
    the various submodules.
    """

    time: float = 0.0
    final_t: float = 0.0
    del_t: float = 1.0
    write_t: float = 0.0
    temperature: float = 0.0
    temperature0: float = 0.0
    t_path: List[Tuple[float, float]] = field(default_factory=list)
