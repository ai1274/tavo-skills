# PowerShell and Windows Route

Use this reference for explicit Graphify operations on Windows. Query-only remains the direct JSON route in `query.md`; it does not require the Graphify CLI.

## Fresh Command Discovery

Run from the approved workspace root:

```powershell
$cmd = Get-Command graphify -ErrorAction SilentlyContinue
if (-not $cmd) { throw 'Graphify is not installed or not discoverable on PATH.' }
$cmd | Select-Object Name, CommandType, Source, Path
& $cmd.Source --version
& $cmd.Source --help
if ($LASTEXITCODE -ne 0) { throw "Graphify help failed: $LASTEXITCODE" }
```

Inspect subcommand help before assembling a mutating command. Current help is the command owner. Do not infer syntax or installed capability from `.graphify_version`, this reference, old output, or historical Evidence.

If Graphify is absent, stop. Do not automatically use `pip`, `pipx`, `uv`, `winget`, Chocolatey, Scoop, a downloaded script, or an upgrade command. Installation needs explicit authorization for source, version, destination, network effects, and rollback.

## Path Safety

Resolve paths before a write:

```powershell
$workspace = (Resolve-Path -LiteralPath '.').Path
$corpus = (Resolve-Path -LiteralPath '.\approved-corpus').Path
$output = [IO.Path]::GetFullPath((Join-Path $workspace 'graphify-out'))

if (-not $corpus.StartsWith($workspace, [StringComparison]::OrdinalIgnoreCase)) {
  throw 'Corpus escapes approved workspace.'
}
if (-not $output.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
  throw 'Output escapes approved workspace.'
}
```

Adapt the approved roots rather than copying placeholders. Use `-LiteralPath`, argument arrays, and resolved absolute paths. Do not delete, move, or replace recursive paths without separately verifying the final targets and obtaining approval.

## Side-effect Preview

Before any non-query operation, disclose:

- exact mode, executable/version, and fresh help source;
- corpus/output roots, existing output, overwrite/merge behavior;
- generated files, temporary/cache behavior, CPU/time/disk expectations;
- excluded sensitive, user-data, `.git`, vendor/dependency, prior-output, and binary paths;
- installation or upgrade, if separately proposed;
- network/provider/content-egress, credential source, and cost uncertainty;
- URL/GitHub clone/download effects;
- database push, hooks, watch processes, or MCP server lifecycle;
- focused validation, rollback, and cleanup.

Authorization is granular: local file export does not authorize database push; generating MCP assets does not authorize starting a server; provider access does not authorize installation; a build does not authorize overwriting old output.

## Authorized Build/Update Command

After fresh help confirms the actual subcommand and arguments, build an auditable array:

```powershell
$graphify = (Get-Command graphify -ErrorAction Stop).Source
$arguments = @(
  'CURRENT_SUBCOMMAND'
  '--input', $corpus
  '--output', $output
)

[pscustomobject]@{
  Executable = $graphify
  Arguments = $arguments
  Corpus = $corpus
  Output = $output
}
```

The preview does not authorize execution. Replace placeholders only from fresh help and the approved scope. When authorized:

```powershell
& $graphify @arguments
$status = $LASTEXITCODE
"exit_status=$status"
if ($status -ne 0) { throw "Graphify failed: $status" }
```

Do not test uncertain mutating syntax on real output. Update/recluster may mutate manifests, reports, caches, and visualizations; follow `update.md` only after explicit update authorization.

## Query-only Route

Use `query.md` and parse `graph.json` directly with `Get-Content -Raw | ConvertFrom-Json -Depth 100`. Do not run Graphify, install dependencies, access the network, call `reflect`, use `save-result`, or create vocabulary/cache/result files. Recompute SHA-256 afterward to show that the graph did not change.

## Provider and Credential Safety

Network-backed extraction must be explicitly authorized after naming the provider and selected corpus. It may transmit source content and incur cost. Keep credentials in session-only environment variables or another currently documented ephemeral channel. Never print, persist, embed, or commit secrets; redact credential-bearing errors and URLs.

## Focused Validation

For generated JSON, use an already-installed parser:

```powershell
$graphPath = Join-Path $output 'graph.json'
$item = Get-Item -LiteralPath $graphPath -ErrorAction Stop
$graph = Get-Content -LiteralPath $graphPath -Raw | ConvertFrom-Json -Depth 100
[pscustomobject]@{
  Path = $item.FullName
  Length = $item.Length
  Sha256 = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash
  TopLevelFields = @($graph.PSObject.Properties.Name)
}
```

Inventory only approved output, sample bounded nodes/edges, and compare relevant claims against current repository owners. Record exact commands and exit statuses. Do not run workspace-wide build/test/verify, mirror sync, or package gates unless separately authorized.

## Stop Conditions

Stop when the target, mode, owner, output, overwrite behavior, or CLI syntax is ambiguous; when installation, generated writes, network/provider egress, clone/download, database mutation, hooks, or long-running processes lack authorization; when a path escapes the approved root; when credentials or sensitive content would be exposed; or when cleanup/rollback cannot be bounded.
