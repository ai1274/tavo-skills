---
name: web-design-guidelines
description: Review web and WebView UI code for Web Interface Guidelines compliance. Use for web accessibility, UX, or standards audits and to verify affected web UI after a change.
metadata:
  author: vercel
  version: "1.1.0"
  argument-hint: <file-or-pattern>
---

# Web Interface Guidelines

Review web interface code for compliance with Web Interface Guidelines. For a WebView, review the rendered web layer and use host-specific guidance for native behavior.

## How It Works

1. Read the bundled guidelines at [references/command.md](references/command.md)
2. Use the files or pattern supplied by the caller. Otherwise, infer the scope from the affected UI files in the current task or diff. Ask for the smallest missing scope only if the UI owner remains ambiguous.
3. Check every applicable rule in the bundled guidelines. Record runtime-only checks as unverified when only source is available.
4. Report actionable findings in terse `file:line` format. In a routed implementation, apply only fixes covered by the parent task and summarize the verification.

## Guidelines Source

The rules are bundled with this skill in the [references/command.md](references/command.md) file. Read that file before each review. Do not fetch rules from the network.

The snapshot is pinned to a specific upstream commit:

Source: https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md

SHA-256: `d246b026f4f29b5823a9cc857f9edf3d2507002e055e32040cadeaf3b38e0234`

The file contains all the rules and output format instructions.
Where it says `$ARGUMENTS`, use the files or pattern the user asked to review.

## Updating the Guidelines

To update the snapshot to a newer upstream version:

1. Get the latest commit SHA: `gh api repos/vercel-labs/web-interface-guidelines/commits/main --jq .sha`
2. Download it: `curl -fsSL https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/<SHA>/command.md -o references/command.md`
3. Review the changes, then update the Source URL and SHA-256 above (`shasum -a 256 references/command.md`)
4. Regenerate `skills/web-design-guidelines.zip` so it matches the updated folder

## Usage

When a user provides a file or pattern argument:
1. Read [references/command.md](references/command.md)
2. Read the specified files
3. Apply all rules from the guidelines
4. Output findings using the format specified in the guidelines

If no files are specified, use the scope inference above.
