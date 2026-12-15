"""Reject a suffix edit that changes reference context already visible to S0.

This checks reference identity only. It neither certifies acquisition nor resets,
steps, or preserves a controller session; the caller must keep that session alive.
"""
from numbers import Integral

import numpy as np


def check_handoff(previous, proposed, *, target_cursor, lookahead_rows=40):
    """Require the complete prefix through target_cursor + lookahead_rows.

    target_cursor is the next target used by the last policy observation, not a
    recorded physical-state row. Native state row k normally precedes target k+1.
    Both references must contain the horizon; padding after an observed clip end
    changes future-valid flags and is not an equivalent continuation.
    """
    for name, value in (("target_cursor", target_cursor), ("lookahead_rows", lookahead_rows)):
        if isinstance(value, bool) or not isinstance(value, Integral) or value < 0:
            raise ValueError(f"{name} must be a nonnegative integer")
    stop = int(target_cursor + lookahead_rows + 1)
    fields = ("thing", "wrist", "fingers", "has_interaction", "link_pos")
    checked = []
    for key in fields:
        required = key in ("thing", "wrist", "fingers")
        if key not in previous or key not in proposed:
            if required or key in previous or key in proposed:
                raise ValueError(f"handoff requires matching {key} fields")
            continue
        before, after = np.asarray(previous[key]), np.asarray(proposed[key])
        if before.ndim < 1 or after.ndim < 1 or min(len(before), len(after)) < stop:
            raise ValueError(f"{key}: the protected future horizon is not present")
        a, b = before[:stop], after[:stop]
        if a.shape != b.shape or a.dtype != b.dtype:
            raise ValueError(f"{key}: protected reference shape or dtype changed")
        if not np.isfinite(a).all() or not np.isfinite(b).all():
            raise ValueError(f"{key}: protected reference is nonfinite")
        different = np.flatnonzero(np.any((a != b).reshape(stop, -1), axis=1))
        if len(different):
            raise ValueError(f"{key}: protected reference changed at row {different[0]}")
        checked.append(key)
    return {"target_cursor": int(target_cursor), "lookahead_rows": int(lookahead_rows),
            "protected_through_row": stop - 1, "first_mutable_row": stop,
            "checked_fields": checked, "reference_context_preserved": True}
