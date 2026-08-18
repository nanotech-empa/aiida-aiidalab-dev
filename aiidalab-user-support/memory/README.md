# AiiDAlab User Support Memory

This is the curated, anonymized record of recurring AiiDAlab support patterns. It is neither a transcript archive nor a live service-status source.

## Topic index

| Topic | Scope |
| --- | --- |
| [Slack support history](topics/slack-support-history.md) | Complete `#aiidalab` import, durable patterns, dated incidents, superseded procedures, and knowledge gaps |

Machine-readable Slack coverage is stored in
[`slack-sync-state.json`](slack-sync-state.json).

## Rules

1. Read the operational reference before acting.
2. Use memory for historical patterns, then re-verify versions, paths, keys, cluster configuration, and service state.
3. Never expose or restore source names, account identifiers, PKs, screenshots, private paths, or credentials.
4. Curate resolved or explicitly unresolved evidence; distinguish durable, dated, hypothetical, and superseded information.
5. Prefer maintained documentation and repository links over Slack when both exist.

## Incremental Slack synchronization

When asked to update support memory from Slack:

1. Read `slack-sync-state.json`; verify the channel ID and current high-water mark.
2. Read new top-level channel messages starting inclusively at
   `newest_top_level_message_ts`, then deduplicate by Slack timestamp.
3. Re-page the complete channel history to discover changed reply counts and
   old threads that received new replies. Until a per-thread state index is
   introduced, re-read every thread. A top-level watermark alone cannot detect
   a new reply to an old parent safely.
4. Curate only new, corrected, superseded, or newly verified conclusions. Do
   not store transcripts or identities.
5. Update the topic metadata, totals, high-water mark, and scan timestamps only
   after the complete scan succeeds. Never advance state after a partial read,
   parse error, interruption, or unresolved rate limit.
6. Validate the skill and commit memory plus sync state atomically.

Do not persist Slack pagination cursors: they are opaque transport tokens, not
durable evidence checkpoints. Use Slack message timestamps as watermarks.
