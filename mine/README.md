# Mining toolkit

Failure-mode detectors over the coordination-log schema (`../data/SCHEMA.md`), plus an
AIDev-style PR-history loader for the "invisible in PRs" contrast.

**Detectors are pre-registered** — their definitions are fixed here before measurement to
avoid p-hacking. Each maps to a row of Table~\ref{tab:taxonomy} in the paper.

| Detector | File | Definition |
|---|---|---|
| Abandoned claim | `detectors/abandoned_claim.py` | lease with `lock_outcome=expired` and no later `released`/`state_changed(closed)` on the same issue by that actor |
| Lock starvation | `detectors/lock_starvation.py` | per-resource run of `lock_outcome=denied` above threshold and/or long acquire-wait tail |
| Label/dep churn | `detectors/churn.py` | `label_added`/`removed` (or dep add/remove) thrash on the same target by distinct actors within a window |
| Redundant rediscovery | `detectors/redundant_rediscovery.py` | near-duplicate `memory`-labeled issue bodies created by distinct actors |
| Deadlock attempt | `detectors/deadlock_attempt.py` | dependency edge rejected by cycle detection (recorded as a denied dep event) |
| Race-to-close | `detectors/race_to_close.py` | concurrent `state_changed` on one issue where LWW silently drops an actor's intent |

`pr_contrast/aidev_loader.py` loads PR/commit history and reports which mined patterns are
recoverable from PRs alone (the AIDev view) vs. only from the coordination log.

## Usage

```bash
python -m mine.run --log ../data/coordination-log.csv --out ../figures/
```
