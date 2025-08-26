"""Utility functions translated from the Fortran ``UTIL_FUNC`` module.
"""
from __future__ import annotations

from typing import List, Tuple

from .common_variables import SimulationState


def t_profile(state: SimulationState) -> None:
    """Update the transient temperature along the pre-defined path.

    The original Fortran routine advances through ``T_path`` as time
    increases.  ``state.t_path`` is a list of ``(time, temperature)``
    pairs defining piecewise-linear segments.  The function stores the
    current segment index as an attribute on the function to mimic the
    ``SAVE`` variable behaviour from Fortran.
    """
    path: List[Tuple[float, float]] = state.t_path
    if not path or len(path) < 2:
        return

    i = getattr(t_profile, "segment_index", 0)
    while i < len(path) - 1 and state.time >= path[i + 1][0]:
        i += 1
    t_profile.segment_index = i

    if i >= len(path) - 1:
        state.temperature = path[-1][1]
        return

    lowertime, lowertemp = path[i]
    uppertime, uppertemp = path[i + 1]

    slope = (uppertemp - lowertemp) / (uppertime - lowertime)
    state.temperature = slope * (state.time - lowertime) + lowertemp
