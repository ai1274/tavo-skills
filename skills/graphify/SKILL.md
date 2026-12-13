---
name: graphify
description: "Use only when the user explicitly asks to build, update, query, inspect, or export Graphify, or explicitly asks to use an existing graphify-out artifact. Do not trigger for ordinary codebase, architecture, search, or Tavo workspace questions merely because Graphify exists."
---

# Graphify

Operate Graphify deliberately: select a bounded mode, refresh current facts, disclose side effects before they happen, and distinguish graph evidence from current source owners.

## Native Subagent Startup

When configured as a native subagent default, fully load this procedure once and apply its boundaries without selecting an operation. Default loading requires no graph target or mode and does not install, query, build, update, export, refresh, access the network or start a process. Apply the trigger and freshness checks when the assigned task includes an explicit user request for a Graphify operation. Role permissions and frozen paths still apply.

## Freshness

Graph outputs are snapshots, not current truth. Before every operation:

1. Confirm the requested mode: `query`, `build`, `update`, `export`, `add/watch`, or integration.
2. Confirm the target root and expected `graphify-out/graph.json` path.
3. Re-read the current files that own the behavior being discussed. In a Tavo workspace, read the active instructions, feature contract, source, tests, and build owner required by the task; the graph is supplementary evidence only.
4. For CLI operations, inspect the current Graphify installation and command help before relying on its syntax. For a read-only query, inspect the JSON directly with an existing parser. Do not infer capabilities from `.graphify_version`, old output, this Skill, or historical logs.
5. Treat graph counts, hashes, versions, timestamps, schemas, command output, and prior Evidence sections as stale until refreshed in the current run.
6. Record the exact artifact and observable freshness fields. If freshness cannot be established, label the answer `unknown` or `snapshot-only`.

This Skill intentionally defines no fixed historical Evidence baseline.

## Quick / Fast Path

### Existing graph query — read-only

When the user explicitly asks to query or use an existing `graphify-out`:

1. Locate the exact `graphify-out/graph.json` without creating files.
2. Read it directly using `references/query.md`.
3. Do not install, access the network, rebuild, update, reflect, save results, create vocabulary/cache files, or mutate the graph.
4. Cite fields actually present in the artifact.
5. Re-read current owner files before treating a graph claim as current repository truth.

If `graph.json` is missing or unreadable, stop. Do not silently turn a query into a build.

### Build/update/export

For an explicit build, update, or export request:

1. Produce a side-effect preview.
2. Obtain any missing authorization for installation, network access, generated-output writes, long-running processes, or external mutation.
3. Prefer the current installed CLI and fresh `--help` output.
4. Follow `references/windows.md` on Windows or `references/build-pipeline-posix.md` on POSIX.
5. Verify only the requested outputs and report fresh evidence.

## Trigger and Non-trigger Rules

Trigger only when the user explicitly requests one or more of:

- build/rebuild, update, or recluster a Graphify graph;
- query, trace, explain, or inspect an existing Graphify graph;
- export Graphify output;
- use an existing `graphify-out` as evidence;
- configure Graphify add/watch, hooks, MCP, Obsidian, wiki, merge, or database integration.

An explicit Graphify operation or request to use an existing graph in the current user task qualifies through `$tavo` without a second `$graphify` tag. Resolve the graph from the named path or the unambiguous project root. A skill tag or a mention in a skill list, attachment, or repository file alone selects no operation. Ordinary architecture, search, review, and debugging stay with the current repository owners.

## Skill Boundary and Composition

Graphify creates and reads graph artifacts; it does not own product behavior, repository policy, or external service truth.

- Compose with the active project Skill for owner discovery, allowed paths, generated-file rules, and verification gates.
- In Tavo workspaces, Graphify is supplementary. Current contracts, source, tests, package/build owners, and live readback outrank graph output.
- Compose with browser, media, MCP, database, GitHub, or deployment Skills only when the requested mode requires them and authorization covers their side effects.
- Graphify installation is not permission to install Python, system packages, media tools, drivers, clients, or model backends.
- Do not edit mirrors, registries, package files, lock files, shared config, hooks, or generated output unless the task explicitly owns those paths.
- Keep credentials session-only. Never persist or echo API keys, passwords, tokens, or private URLs.

## Tavo Workspace Custom Instructions

- Apply the same operation triggers when routed through Tavo. Open `references/tavo-workspace.md` for the Tavo-specific query, build, and update workflow.
- Before any build or update, resolve and display the exact corpus root, output root, overwrite rule, excluded paths, and rollback. Require workspace-contained output inside the explicitly approved workspace.
- Exclude credentials, user data, `.git`, dependency/vendor trees, `node_modules`, coverage/build output, private logs, prior `graphify-out`, and every path outside the approved corpus unless the user explicitly expands scope.
- Existing-graph query-only stays read-only: do not implicitly install, access the network, rebuild, update, reflect, save results, create caches, or mutate the artifact.
- In Tavo workspaces, current contracts, source, tests, package/build owners, and live readback outrank graph evidence. Re-read the relevant owners before presenting a graph claim as current product truth.
- Authorization remains granular: local build does not authorize provider/content egress, database push, hooks, MCP server startup, watch processes, installation, or upgrade.

## Mode and Side-effect Matrix

| Mode | Default | Effects requiring disclosure/authorization |
| --- | --- | --- |
| Query/path/explain existing graph | Read-only | None; direct JSON read only |
| Build/rebuild | Write | Creates/replaces `graphify-out/**`; CPU/time cost |
| Update/recluster | Write | Mutates graph, manifests, reports, caches, visualizations |
| Export | Write | Creates files; push variants mutate external databases |
| GitHub/URL/add | Network + write | Clones/downloads and writes corpus/output files |
| LLM extraction | Network + credentials | Sends selected content; may incur cost |
| Media transcription | Install/compute + write | Optional packages/models and intermediate files |
| Watch/MCP server | Long-running | Watches files or exposes stdio until stopped |
| Hook/native integration | Repository mutation | Writes hooks or instruction/config files |
| Install/upgrade | Environment + network | Changes tools and output compatibility |

Authorization for one row does not authorize another. Query is not permission to rebuild; build is not permission to install, call a provider, clone URLs, push databases, or install hooks.

## Read-only Query Mode

Follow `references/query.md`.

- Read only the named graph and explicitly requested existing reports/exports.
- Do not run `reflect`, `save-result`, update/build, or any command that may write.
- Do not create vocabularies, caches, temporary files, lessons, reports, or corrections.
- Do not install dependencies or access the network.
- If parsing needs an unavailable runtime, stop or use another already-installed read-only parser.
- Separate `verified graph snapshot`, `verified current owner`, `inference`, and `unknown`.

## Build Mode

A build requires an explicit request and an approved writable output path.

1. Inventory the corpus without modifying it.
2. Check installed command and fresh help.
3. Preview input/output, ignored/sensitive paths, local versus network extraction, expected outputs, overwrite behavior, and integrations.
4. If Graphify is missing, stop and request install authorization. Never auto-install or auto-upgrade.
5. For an LLM backend, disclose content egress, provider, credential source, cost uncertainty, and local fallback; require explicit network authorization.
6. Run the platform route and preserve exact command/output evidence.
7. Verify artifacts directly; build success alone is not semantic correctness.

Never ingest credentials, user data, `.git`, dependency/vendor trees, existing graph output, or sensitive logs without explicit scope review.

## Update, Export, and Integrations

- `references/update.md`: explicit incremental update/recluster only; mutating.
- `references/exports.md`: explicit wiki, Neo4j/FalkorDB, SVG, GraphML, MCP, or benchmark.
- `references/add-watch.md`: explicit URL ingestion or watch mode.
- `references/github-and-merge.md`: explicit clone/merge.
- `references/hooks.md`: explicit hook/native integration.
- `references/transcribe.md`: explicit media transcription.

Refresh current CLI help/schema first. If it conflicts with a reference, stop and adapt from the current owner. File export does not authorize database push; local MCP generation does not authorize starting a server; hook instructions do not authorize repository edits.

## Evidence and Reporting

Use:

- `verified`: observed this run from current files, direct JSON parsing, fresh command output, or authoritative readback;
- `inference`: supported but not directly observed;
- `unknown`: unavailable, stale, ambiguous, unverified, or blocked.

For each operation report exact target/mode, command, exit status, changed files, network/install/provider/database/process effects, rollback/cleanup, freshness limits, and current-owner rereads. Do not claim currentness because a graph parses. Do not invent edges. Preserve `EXTRACTED`, `INFERRED`, or `AMBIGUOUS` when present.

## Validation

### Skill bundle

When the host provides the optional skill-creator validator, use its actual script path and the Graphify skill directory being reviewed. Resolve both paths from the current installation.

```powershell
$env:PYTHONUTF8 = '1'
python "<path-to-skill-creator>/scripts/quick_validate.py" "<path-to-graphify-skill>"
```

When the validator is unavailable, perform the bundle checks below directly.

Also check frontmatter keys; `SKILL.md` below 500 lines/5,000 words; all resources listed; query-only has no write/install/network step; platform references disclose side effects; and no fixed historical Evidence baseline. Do not run mirror sync, registry updates, package tests, workspace build, or repository-wide verification unless separately authorized.

### Operations

- Query: JSON parses, cited IDs/edges exist, and target files do not change.
- Build/update: requested artifacts parse and sampled nodes/edges agree with current owners.
- Export: local file parses/opens; external push needs authoritative readback.
- Watch/MCP: startup is not functional proof; validate only requested interaction and stop/cleanup.

## Stop Conditions

Stop and report when:

- a selected Graphify operation lacks an explicit request for Graphify or an existing `graphify-out` (default procedure loading alone selects no operation);
- query mode lacks readable `graph.json`;
- target, owner, allowed path, output, overwrite rule, or mode is ambiguous;
- write/install/upgrade/network/clone/provider/database/hook/process effects lack authorization;
- credentials would need persistence or exposure;
- current CLI help/schema conflicts with a reference;
- sensitive or out-of-scope content would be ingested;
- graph evidence conflicts with current owners;
- rollback/cleanup cannot be bounded;
- validation crosses allowed paths or needs an unapproved broad gate.

Do not turn a stop into an implicit build, install, network call, or mutation.

## Resources

All bundled canonical resources are discoverable here:

- `.graphify_version` — bundle metadata only, never an installed-version/Evidence baseline.
- `agents/openai.yaml` — discovery metadata and default routing prompt.
- `references/query.md` — strict read-only query/path/explain.
- `references/tavo-workspace.md` — Tavo-specific code-only build, read-only query, update, and evidence boundaries.
- `references/windows.md` — PowerShell/Windows routing.
- `references/build-pipeline-posix.md` — longer POSIX/Bash authorized build routing.
- `references/update.md` — mutating update/recluster details.
- `references/extraction-spec.md` — schema and provenance rules.
- `references/exports.md` — exports, database pushes, MCP, benchmark.
- `references/add-watch.md` — URL ingestion and watch effects.
- `references/github-and-merge.md` — clone and cross-repo merge effects.
- `references/hooks.md` — repository hook/instruction mutation.
- `references/transcribe.md` — media dependencies/models/intermediates.
