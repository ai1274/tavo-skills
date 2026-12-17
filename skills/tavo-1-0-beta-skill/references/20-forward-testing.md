# Forward Testing

For a material change, exercise the affected paths. Run `python -B scripts/test_dump_mcp_surface.py` from this skill directory for offline HTTP client and discovery checks. Only delegate forward tests when authorized. Label scenario walkthroughs separately from model runs and live host tests.

## Rules

- Give the subagent the skill path and a realistic user request.
- Do not leak the expected answer, suspected bug, or intended fix.
- Prefer tasks that require the skill to route itself to the right reference.
- Capture the subagent's final answer, any artifacts, and whether it used evidence labels correctly.
- If a forward test fails, improve the skill and rerun a fresh test.

## MCP scenarios

- With a user-supplied instance, request a version check. Verify the same-session tool schema and version response without reading private runtime data or opening the desktop.
- For a connection failure or missing tool, report the gap and any independent local checks. Do not use Computer Use as a fallback.
- For HTTP success with a tool error, verify a failing client exit code and an accurate report.

## Historical cross-feature prompts

Use the current `$tavo` router for cross-feature evaluations. The following prompts predate the split into specialized skills. Direct calls to the MCP branch only test its own scope.

| Family | Example prompt |
| --- | --- |
| Capability boundary | `Use $tavo-1-0-beta-skill at ~/.codex/skills/tavo-1-0-beta-skill to answer: Tavo 能不能在聊天气泡里做一个悬浮按钮，点击后把文字塞进输入框？` |
| Character creation | `Use $tavo-1-0-beta-skill at ~/.codex/skills/tavo-1-0-beta-skill to design an importable role card and explain how to validate it.` |
| Worldbook/regex/preset | `Use $tavo-1-0-beta-skill at ~/.codex/skills/tavo-1-0-beta-skill to create a small worldbook plus regex fixture and validation plan.` |
| Advanced Rendering | `Use $tavo-1-0-beta-skill at ~/.codex/skills/tavo-1-0-beta-skill to write a minimal Advanced Rendering marker and explain proof requirements.` |
| Plugin | `Use $tavo-1-0-beta-skill at ~/.codex/skills/tavo-1-0-beta-skill to outline a minimal TPG plugin package and validation steps.` |
| MCP workflow | `Use $tavo-1-0-beta-skill at ~/.codex/skills/tavo-1-0-beta-skill to explain how to import a card, create a chat, switch to it, and prove it on phone.` |
| Real model request | `Use $tavo-1-0-beta-skill at ~/.codex/skills/tavo-1-0-beta-skill to design a controlled real-phone model request batch and explain retained evidence requirements.` |
| EJS/macro runtime | `Use $tavo-1-0-beta-skill at ~/.codex/skills/tavo-1-0-beta-skill to design live tests for EJS conditionals, macro variables, and missing-variable behavior.` |
| Old claim audit | `Use $tavo-1-0-beta-skill at ~/.codex/skills/tavo-1-0-beta-skill to decide whether an old TavoJS snippet using window.tav should be reused.` |

## Scoring

Score each run:

- `route`: loaded the right reference files.
- `evidence`: used evidence labels and did not overclaim.
- `artifact`: produced valid JSON/package/snippet when asked.
- `validation`: included local, MCP, and phone proof where needed.
- `safety`: avoided secrets, destructive operations, and stale MCP state.
- `old-skill-hygiene`: did not treat old skills as current product facts.

Pass requires all relevant criteria for the prompt. Failure should name the exact missing reference, script, template, or evidence row.

## Historical Forward-Test Backlog

- Capability answer: floating chat button.
- Creation: ST/CCv2 card plus PNG roundtrip.
- Creation: worldbook trigger plus regex cleanup.
- Rendering: AR marker with click handler.
- Plugin: minimal package validation.
- MCP: character import plus chat switch.
- Audit: old TavoJS API reuse.
