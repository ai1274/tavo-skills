# Querying an Existing Graph — Strict Read-only Route

Use this reference only when the user explicitly asks to query, inspect, trace, explain, or use an existing `graphify-out/graph.json`.

## Boundary

Query mode is read-only. It may read the selected JSON and current repository owners, but it must not:

- install or upgrade Graphify or another dependency;
- access the network or call a provider;
- build, update, recluster, reflect, merge, or repair a graph;
- run `save-result` or create vocabulary, cache, report, temporary, or result files;
- modify metadata, timestamps, hooks, databases, or long-running processes;
- silently fall back to build mode when the artifact is absent.

If a required parser is unavailable, stop or use another already-installed read-only parser. Obtain separate authorization before leaving query mode.

## Freshness and Target Selection

1. Confirm the exact workspace root and requested `graphify-out` directory.
2. Resolve exactly one `graph.json`; do not choose among ambiguous candidates.
3. Record its absolute path, byte length, last-write time, and SHA-256 before querying.
4. Parse fields that are actually present. Do not assume a schema from this reference or an older artifact.
5. In a Tavo workspace, re-read the current instructions, contract, source, tests, and build owner needed for the claim. Graph evidence is supplementary and may be stale.

PowerShell read-only inspection:

```powershell
$graphPath = (Resolve-Path -LiteralPath '.\graphify-out\graph.json').Path
$item = Get-Item -LiteralPath $graphPath
$hash = (Get-FileHash -LiteralPath $graphPath -Algorithm SHA256).Hash
$graph = Get-Content -LiteralPath $graphPath -Raw | ConvertFrom-Json -Depth 100
[pscustomobject]@{
  Path = $graphPath
  Length = $item.Length
  LastWriteTimeUtc = $item.LastWriteTimeUtc
  Sha256 = $hash
  TopLevelFields = @($graph.PSObject.Properties.Name)
}
```

POSIX systems may use an already-installed read-only JSON parser. Do not install `jq`, Graphify, Python packages, or any other tool merely to query.

## Schema Discovery

Inspect the parsed object before selecting nodes or edges:

- identify the actual node and edge collections;
- list representative property names without dumping sensitive bodies;
- determine the actual ID, source, type, and provenance fields;
- preserve labels such as `EXTRACTED`, `INFERRED`, or `AMBIGUOUS` when present;
- treat missing fields as missing, not as implied defaults.

PowerShell helper for bounded field discovery:

```powershell
function Get-FieldNames($value) {
  @($value.PSObject.Properties.Name | Sort-Object -Unique)
}

Get-FieldNames $graph
# After discovering collection names, sample only a bounded number in memory:
# @($graph.nodes) | Select-Object -First 3 | ForEach-Object { Get-FieldNames $_ }
```

Adjust `nodes` and `edges` only after confirming those collection names exist.

## In-memory Query Patterns

All filtering and traversal stays in memory. Examples below are templates, not schema claims.

### Term match

```powershell
$term = 'requested-term'
$matches = @($graph.nodes) | Where-Object {
  $_.name -like "*$term*" -or
  $_.label -like "*$term*" -or
  $_.summary -like "*$term*"
}
$matches | Select-Object -First 50
```

### One-hop expansion

```powershell
$nodeId = 'confirmed-node-id'
$incident = @($graph.edges) | Where-Object {
  $_.source -eq $nodeId -or $_.target -eq $nodeId
}
$incident | Select-Object -First 100
```

### Bounded breadth-first path search

Use confirmed ID/source/target fields and a small maximum depth. Maintain `visited`, predecessor, and edge maps in memory. Stop on the first confirmed target or the depth limit. Never invent a path when no path exists.

For every reported path:

1. verify every cited node ID exists;
2. verify every cited edge connects the adjacent IDs;
3. report direction and relationship exactly as stored;
4. retain provenance/confidence fields when present;
5. label interpretation separately from stored graph facts.

### Explain a claim

Return the smallest supporting subgraph: cited node fields, connecting edge fields, source/provenance fields, artifact fingerprint, and current-owner comparison. Avoid dumping the complete graph or sensitive source text.

## Validation

Before reporting:

1. Recompute SHA-256 and confirm the artifact did not change during the query.
2. Confirm every cited ID and edge exists in the parsed artifact.
3. Confirm no file, process, database, hook, or network side effect was created by this route.
4. Separate `verified graph snapshot`, `verified current owner`, `inference`, and `unknown`.
5. State that successful parsing does not prove the graph is current or semantically correct.

## Stop Conditions

Stop when the graph is missing, unreadable, ambiguous, too large to inspect safely with available resources, or changes during the query; when the schema cannot support the requested claim; when current owners conflict with graph evidence; or when completing the request would require installation, network access, generated writes, update/build, external mutation, or out-of-scope reads.
