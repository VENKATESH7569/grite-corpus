# Datasheet: grite coordination-log dataset

Following Gebru et al., *Datasheets for Datasets*. To be completed when the T2 runs are frozen.

## Motivation
- **Purpose.** Capture the *pre-PR* multi-agent coordination process (task claims, locks,
  edits, dependencies) that PR-outcome datasets such as AIDev cannot observe.
- **Created by / funded by.** Omitted for double-blind review.

## Composition
- **Instances.** One row per coordination event (see `SCHEMA.md`).
- **Source.** `T2` agent-in-the-loop runs: $\geq 2$ LLM-agent vendors working concurrently on
  3–5 real OSS repositories, coordinating through grite.
- **Counts.** TBD (events, runs, repos, agents).
- **Sensitive content.** Issue titles/bodies may contain repo text; see anonymization.

## Collection
- **Mechanism.** Direct export of grite's append-only WAL + lock-lease refs at frozen commit.
- **Timeframe.** TBD.

## Preprocessing / anonymization
- Actor IDs hashed; actor labels and repo names replaced with stable pseudonyms for the
  double-blind release. Signatures verified pre-anonymization; `sig_valid` retained.

## Uses
- Mining multi-agent coordination failure modes; benchmarking coordination substrates.
- **Out of scope.** Not a code-quality or PR-acceptance benchmark.

## Distribution & maintenance
- License: TBD (permissive, data-only). Versioned; pinned in `../MANIFEST.toml`.
