"""Centralized safety-floor wrapper for model functions.

Every model function (pressure / heat / mass) is called through
``apply_safety_floors`` before it runs.  The wrapper clips each keyword
argument in ``kwargs`` that has an entry in ``config.SAFETY_FLOORS`` to the
specified bounds, replacing NaN / inf with the floor value.  Keys not in
SAFETY_FLOORS pass through untouched.

This replaces the old pattern where each model had its own ``_safe()`` helper
and per-argument clipping.  Now there's one place to edit floors, and model
code can focus on physics.
"""
import numpy as np

from config import SAFETY_FLOORS

__all__ = ['apply_safety_floors', 'safe_kwargs']


def _apply_floor(arr, bound):
    """Clip an array-like value to the given bound(s).

    ``bound`` can be:
      - a scalar → treated as a minimum (floor only)
      - a (min, max) tuple → clip to both ends

    Non-finite entries (NaN, inf, -inf) are replaced with the min value
    before clipping, so the result is always finite.
    """
    if isinstance(bound, tuple):
        lo, hi = bound
    else:
        lo, hi = bound, None

    if isinstance(arr, np.ndarray):
        # Replace non-finite with lo, then clip
        if not np.all(np.isfinite(arr)):
            arr = np.where(np.isfinite(arr), arr, lo)
        if hi is not None:
            return np.clip(arr, lo, hi)
        else:
            return np.maximum(arr, lo)
    else:
        # Scalar
        if not np.isfinite(arr):
            return lo
        if hi is not None:
            return min(max(arr, lo), hi)
        else:
            return max(arr, lo)


def safe_kwargs(kwargs):
    """Return a copy of *kwargs* with safety floors applied to known keys.

    Only keys present in ``config.SAFETY_FLOORS`` are modified; everything
    else passes through unchanged.  Non-array scalars are also clipped.
    """
    if not SAFETY_FLOORS:
        return kwargs
    out = dict(kwargs)
    for key, bound in SAFETY_FLOORS.items():
        if key in out:
            out[key] = _apply_floor(out[key], bound)
    return out


def apply_safety_floors(func):
    """Decorator / wrapper: apply safety floors to a model function's kwargs.

    Usage::

        @apply_safety_floors
        def my_model(Re_G, Pr_G, **kwargs):
            ...

    Or as a wrapper::

        safe_func = apply_safety_floors(raw_func)

    The wrapped function accepts the same arguments; floors are applied
    silently before the real function runs.
    """
    def wrapper(**kwargs):
        return func(**safe_kwargs(kwargs))
    wrapper.__name__ = getattr(func, '__name__', 'wrapped_model')
    wrapper.__doc__ = getattr(func, '__doc__', '')
    return wrapper
