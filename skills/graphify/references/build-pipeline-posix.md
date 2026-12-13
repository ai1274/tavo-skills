# Authorized POSIX Build Pipeline

Use this route only for an explicit Graphify build/rebuild request on a POSIX host. It is intentionally outside the main Skill because build orchestration is long, mutating, and platform-specific.

## Authorization Boundary

A build writes generated output and may consume substantial CPU/time. Installation, upgrade, network/provider access, URL/GitHub ingestion, database push, hook edits, and long-running services are separate authorization domains. Do not infer one from another.

Never automatically run `pip`, `pipx`, `uv tool install`, `brew`, `apt`, `curl`, `wget`, or an upgrade command. If Graphify is absent or incompatible, stop and request explicit installation authorization with the proposed source, version, destination, and rollback.

## Fresh Discovery

From the approved workspace root:

```bash
set -u
command -v graphify
# Run only after command discovery succeeds.
graphify --version
graphify --help
```

Use fresh help as the command owner. `.graphify_version`, old logs, this reference, and an existing `graphify-out` are not proof of the installed version or current syntax.

Inspect without writing:

```bash
pwd -P
find . -maxdepth 2 -type f -print | sed -n '1,200p'
```

Bound the inventory. Exclude credentials, user data, `.git`, dependency/vendor trees, prior generated output, large binaries, private logs, and every path outside the approved corpus.

## Side-effect Preview

Before execution, report and confirm:

- absolute corpus root and writable output root;
- whether output exists and the overwrite/merge rule;
- included and excluded paths, size limits, and sensitive-content review;
- installed executable/version and the fresh help subcommand selected;
- local extraction versus provider-backed extraction;
- provider/content-egress destination, credential source, and cost uncertainty;
- generated files, temporary/cache behavior, CPU/time expectations;
- rollback (normally preserving or removing only newly generated approved output);
- validation commands and stop conditions.

Never delete or replace existing output without explicit approval. Do not create a backup outside the allowed paths.

## Build Command Assembly

Derive flags from current `graphify --help` and the selected subcommand help. Do not copy stale flags verbatim. Assemble the command as an array so paths stay quoted and auditable:

```bash
corpus_root='/absolute/approved/corpus'
output_root='/absolute/approved/corpus/graphify-out'

# Replace BUILD_SUBCOMMAND and documented flags only after fresh help inspection.
cmd=(graphify BUILD_SUBCOMMAND)
cmd+=(--input "$corpus_root")
cmd+=(--output "$output_root")

printf 'command:'
printf ' %q' "${cmd[@]}"
printf '\n'
```

The preview above does not authorize execution. After the user approves the exact write/network scope, execute the confirmed array once:

```bash
"${cmd[@]}"
status=$?
printf 'exit_status=%s\n' "$status"
exit "$status"
```

If current help uses different positional arguments or flag names, adapt to it and record the actual command. Never probe uncertain mutating syntax against real output.

## Local versus Provider Extraction

Prefer local extraction when it meets the request. Provider-backed extraction requires explicit network/content-egress authorization. Keep credentials session-only, pass them through the documented runtime channel, and never echo them or write them into shell history, config, output, reports, or logs.

A successful request or non-empty graph does not prove extraction quality. Preserve provenance and distinguish extracted, inferred, ambiguous, and unknown facts.

## Focused Validation

Validate only approved outputs:

```bash
output_root='/absolute/approved/corpus/graphify-out'
test -f "$output_root/graph.json"
python3 - "$output_root/graph.json" <<'PY'
import json, pathlib, sys
path = pathlib.Path(sys.argv[1])
with path.open('r', encoding='utf-8') as handle:
    graph = json.load(handle)
print({"path": str(path), "top_level": sorted(graph) if isinstance(graph, dict) else type(graph).__name__})
PY
```

Use `python3` only if already installed; do not install it for validation. Then sample bounded nodes/edges, compare claims with current repository owners, inventory actual generated files, and record command exit statuses. Do not run repository-wide build/test/verify unless separately authorized.

## Stop Conditions

Stop if the target or output is ambiguous; Graphify/current help is unavailable; installation, overwrite, network, provider egress, or generated writes lack authorization; credentials would be exposed; sensitive content is in scope; disk/time limits are unsafe; output escapes the approved root; current help conflicts with the plan; or rollback cannot be bounded.
