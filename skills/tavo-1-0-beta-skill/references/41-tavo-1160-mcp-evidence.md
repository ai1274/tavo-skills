# Tavo 1.16.0 MCP public discovery — 2026-12-13

**Evidence tier:** live MCP runtime, read-only; specific to the user-authorized local instance on this date. Do not present this as an official changelog, universal rollout, or device/host behavior proof.

Direct HTTP JSON-RPC initialized server `tavo` version `1.16.0`. The public `tavo_app_version` tool returned `1.16.0`; `tavo_app_version_number` returned `1160`. Negotiated protocol: `2025-06-18`. Public catalogue: 112 tools, 21 resources, 8 resource templates and 0 prompts. All 19 advertised public documentation/capability/schema resource bodies selected for public discovery were read successfully.

The same-session `tavo://docs/plugins/compatibility` declares `contributes.htmlFragments.fullscreen` and `tavo.app.getEnvironment()` with `since: 1.16.0` and `affectsMinimum: true`. A fullscreen fragment sets `fullscreen: true` on a supported `/chat` or `/chat/body/...` path, declares `minAppVersion >= 1.16.0`, starts hidden, and can be opened with `await tavo.ui.open(fragmentId)`. Use runtime-reported fullscreen safe areas and avoid the close-button rectangle; clean up close/layout handlers; request landscape only as needed. `tavo.app.getEnvironment()` reports platform, hardware keyboard and primary pointer; handle unknown values. Derive minimum versions from the maximum `since` of actually used minimum-affecting features, not the latest server version.

The same session's `tavo://docs/tool-calling` says `tavo_web_search` depends on a user-configured Web Search API and compatible native transport. `tavo_web_fetch` is conditional as well. These model-facing tools must be discovered; their documentation does not establish that incoming management MCP exposes them.

**Not accessed or tested:** chat/private user data, runtime/status data, provider calls, writes, device/UI rendering, plugin install, persistence or permissions. Public discovery is not end-to-end host verification. Reconnect and read the target instance's current compatibility resource before applying this evidence to another installation.
