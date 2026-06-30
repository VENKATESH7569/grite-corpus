"""Detector: lock starvation / convoy.

Signal in the coordination log: repeated `lock_outcome == "denied"` events, i.e. an agent
tried to claim work but every candidate task was already leased. High denial counts (and long
per-actor denial runs) indicate agents starving for work behind a hot set of resources.

Maps to Table~\\ref{tab:taxonomy} row "Lock starvation". Recoverable from PR history: no
(a denied claim never produces a commit).
"""
from collections import defaultdict


def detect(rows):
    """rows: list[dict]. Returns {arm: denied_event_count}."""
    counts = defaultdict(int)
    for r in rows:
        if r["lock_outcome"] == "denied":
            counts[r["run_id"]] += 1
    return dict(counts)


def max_consecutive_denials(rows):
    """Longest run of consecutive denials by a single actor (a convoy proxy), per arm."""
    per_actor_run = defaultdict(lambda: defaultdict(int))
    best = defaultdict(int)
    for r in rows:
        arm, actor = r["run_id"], r["actor"]
        if r["lock_outcome"] == "denied":
            per_actor_run[arm][actor] += 1
            best[arm] = max(best[arm], per_actor_run[arm][actor])
        else:
            per_actor_run[arm][actor] = 0
    return dict(best)
