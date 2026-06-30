# grite-corpus

The coordination-log dataset and pre-registered mining toolkit behind
**"Before the Pull Request: Mining Multi-Agent Coordination"**
([arXiv:2606.19616](https://arxiv.org/abs/2606.19616)).

Autonomous coding agents now open millions of pull requests, yet PR-level
telemetry cannot see *how* concurrent agents coordinate before the PR. This
corpus captures that pre-PR process — task claims, locks, edits, dependencies —
recorded as [grite](https://github.com/neul-labs/grite)'s append-only
coordination log, plus the failure-mode detectors that mine it.

## Contents

| Path | What |
|---|---|
| `data/coordination-log.csv` | The coordination-log dataset, tidy one-row-per-event |
| `data/SCHEMA.md` | Canonical schema (the `grite export --format coordination-log` format) |
| `data/DATASHEET.md` | Datasheet (Gebru et al., *Datasheets for Datasets*) |
| `mine/` | Pre-registered failure-mode detectors (lock starvation, redundant rediscovery, conflicting edits, …) + an AIDev-style PR-contrast loader |
| `scripts/` | Analysis + figure regeneration |
| `MANIFEST.toml` | Reproducibility pin: grite commit + seeds + dataset version |

## Status (read this)

The committed `data/coordination-log.csv` is the **synthetic tier-T1 showcase** —
the `coordination_sim` grid (coordination arms × scenarios × agent counts ×
seeds). The frozen **tier-T2** agent-in-the-loop dataset (≥2 LLM-agent vendors on
real OSS repos) is released on paper finalization; see `data/DATASHEET.md`. The
detectors are **identical** across T1 and T2 and are **pre-registered** here
(definitions fixed before measurement) to avoid p-hacking.

## Use

```bash
python mine/run.py --log data/coordination-log.csv --out figures
```

## Links

- Paper: [arXiv:2606.19616](https://arxiv.org/abs/2606.19616)
- Tool: [github.com/neul-labs/grite](https://github.com/neul-labs/grite)
- Live demo (runs the real grite): [huggingface.co/spaces/neullabs/grite](https://huggingface.co/spaces/neullabs/grite)

## License

MIT.
