# Tavo Workspace Graphify Route

Use this reference when the current user task explicitly requests a Graphify operation or asks to use an existing `graphify-out` in the Tavo workspace. A request through `$tavo` is sufficient to select the workflow. Apply the permissions for the requested mode. Root policy, current feature contracts, source, tests, package/build owners, and live readback remain authoritative. Graph artifacts are snapshots and supplementary evidence.

## Code-only Build

1. Resolve the approved corpus and the workspace-contained output path before writing.
2. Inventory and exclude credentials, user data, `.git`, `node_modules`, dependency/vendor trees, coverage/build output, private logs, existing `graphify-out`, and out-of-scope paths.
3. Prefer the installed CLI's fresh `graphify --help` syntax and `--code-only` when structural code relationships satisfy the request.
4. A code-only build authorizes local generated output and compute only; it does not authorize network/provider access, installation, hooks, database push, MCP startup, or watch processes.
5. Preserve or replace existing output only under the user's explicit overwrite rule, with a bounded rollback.

## Read-only Query

1. Locate the exact existing `graphify-out/graph.json` and compute its current fingerprint.
2. Parse/query the named artifact without rebuild, update, network, install, `reflect`, `save-result`, cache, vocabulary, or result-file writes.
3. Cite only IDs, edges, provenance, and `source_location` fields present in the artifact.
4. Recompute the fingerprint after the query and state that parsing does not prove freshness or semantic correctness.

## Update

1. Treat `graphify update`, reclustering, labeling, report regeneration, and visualization changes as writes requiring explicit authorization.
2. Preview changed inputs, expected output mutations, shrink/overwrite behavior, and rollback.
3. Use `--force` only when graph shrinkage after deletion/refactoring is expected and approved.
4. Revalidate JSON, bounded node/edge samples, manifests, reports, and current source owners after the update.

## Evidence and Freshness

Report the exact command, working directory, executable/version, exit code, generated or unchanged paths, graph fingerprint, node/edge counts when requested, side effects, rollback/cleanup, and freshness limits. Separate verified graph snapshot, verified current owner, inference, and unknown. Never promote Graphify output over current contracts, source, tests, package/build owners, or live readback.
