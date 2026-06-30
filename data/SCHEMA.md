# Coordination-log dataset schema

The canonical export format produced by `grite export --format coordination-log` (see
`../grite`). One row per coordination event, tidy/long form (CSV or JSONL), suitable for
pandas/notebook analysis. The mining detectors in `../mine/` operate on this schema.

## Columns

| Column | Type | Description |
|---|---|---|
| `event_id` | hex (256-bit) | Content-addressed BLAKE2b event identifier (tamper-evident) |
| `parent_id` | hex \| null | Preceding WAL event in this actor's chain |
| `actor_id` | hex (128-bit) | Agent/device that produced the event |
| `actor_label` | string \| null | Human/agent label (anonymized in the release) |
| `ts_ms` | int | Event timestamp (epoch ms) |
| `issue_id` | hex (128-bit) \| null | Target issue/task, if applicable |
| `kind` | enum | Event kind: `issue_created`, `issue_updated`, `comment_added`, `label_added`, `label_removed`, `state_changed`, `dependency_added`, `dependency_removed`, `link_added`, `assignee_added`, `assignee_removed`, `attachment_added`, `context_updated`, `project_context_updated` |
| `target` | string \| null | Affected field/resource (label name, dep target, path, ...) |
| `dep_type` | enum \| null | `blocks` \| `depends_on` \| `related_to` (dependency events) |
| `state` | enum \| null | `open` \| `closed` (state-change events) |
| `lock_resource` | string \| null | Resource hash for lease events (joined from `refs/grite/locks`) |
| `lock_outcome` | enum \| null | `acquired` \| `renewed` \| `released` \| `expired` \| `denied` |
| `lock_ttl_ms` | int \| null | Lease TTL at acquisition |
| `sig_valid` | bool \| null | Ed25519 signature verification result (if signing enabled) |
| `run_id` | string | Experiment/run identifier (joins to manifest) |
| `repo` | string | Target repository (anonymized in the release) |

## Derived join: lock leases

Lock lease records (`refs/grite/locks/<resource_hash>`) are flattened into the same stream as
synthetic `lock_*` rows so that acquire/renew/release/expire/deny sequences are mineable inline
with issue activity (needed for the *abandoned claim* and *lock starvation* detectors).
