"""Detector: redundant rediscovery / redundant completion.

Signal: a `state_changed` (task completion) event flagged `duplicate == 1`, i.e. the task had
already been completed by another agent. Without shared coordination state, agents re-do work
that a teammate already finished.

Maps to Table~\\ref{tab:taxonomy} rows "Redundant rediscovery" / "Race-to-close". Partially
recoverable from PR history (duplicate PRs are visible, but the *coordination cause* is not).
"""
from collections import defaultdict


def detect(rows):
    """rows: list[dict]. Returns {arm: redundant_completion_count}."""
    counts = defaultdict(int)
    for r in rows:
        if r["kind"] == "state_changed" and r["duplicate"] == "1":
            counts[r["run_id"]] += 1
    return dict(counts)
