"""Detector: conflicting edits (cross-actor last-writer-wins races).

Signal: an `issue_updated` event flagged `conflict == 1`. The flag is produced by grite's real
CRDT instrumentation (`IssueProjection::apply_tracked`): a different actor's write overwrote the
value this event targeted. Counts silently-resolved disagreements over the same task field.

Maps to Table~\\ref{tab:taxonomy} row "Race-to-close" / conflicting edits. Recoverable from PR
history: no (the losing write leaves no PR; CRDT resolution is invisible downstream).
"""
from collections import defaultdict


def detect(rows):
    """rows: list[dict]. Returns {arm: conflicting_edit_count}."""
    counts = defaultdict(int)
    for r in rows:
        if r["kind"] == "issue_updated" and r["conflict"] == "1":
            counts[r["run_id"]] += 1
    return dict(counts)
