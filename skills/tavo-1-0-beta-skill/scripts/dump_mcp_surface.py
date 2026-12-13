#!/usr/bin/env python3
"""Dump read-only Tavo MCP surface metadata.

Inputs can come from --url/--auth, environment variables TAVO_MCP_URL and
TAVO_MCP_AUTH, or an endpoint JSON file containing url/auth fields. Authorization
values are redacted in saved output.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import tempfile
import urllib.parse
from pathlib import Path
from typing import Any

from tavo_mcp_client import REQUESTED_PROTOCOL_VERSION, McpClient, redact_credentials, resolve_endpoint

COLLECTIONS = {
    "tools/list": "tools",
    "resources/list": "resources",
    "resources/templates/list": "resourceTemplates",
    "prompts/list": "prompts",
}
READ_METHODS = ("initialize", *COLLECTIONS)

DOC_RESOURCES = [
    "tavo://capabilities",
    "tavo://runtime",
    "tavo://docs/overview",
    "tavo://docs/tools",
    "tavo://docs/write-safety",
    "tavo://docs/macros",
    "tavo://docs/tavojs",
    "tavo://docs/plugins",
]

RESOURCE_READ_KEYWORDS = (
    "capabilities",
    "runtime",
    "docs",
    "schema",
    "schemas",
    "readme",
    "macros",
    "tavojs",
    "plugins",
)


def scrub_url(url: str) -> str:
    parsed = urllib.parse.urlsplit(url)
    return urllib.parse.urlunsplit((parsed.scheme, parsed.netloc, parsed.path, "", ""))


def redact_endpoint(url: str, auth: str) -> dict[str, str]:
    return {"url": scrub_url(url), "auth": "<redacted>" if auth else ""}


def resource_uris_from_list(call_result: dict[str, Any], include_runtime: bool = False) -> list[str]:
    resources = ((call_result.get("result") or {}).get("resources") or [])
    uris: list[str] = []
    for resource in resources:
        uri = resource.get("uri")
        if not isinstance(uri, str):
            continue
        if include_runtime and any(keyword in uri.lower() for keyword in RESOURCE_READ_KEYWORDS):
            uris.append(uri)
        elif uri == "tavo://capabilities" or uri.startswith(("tavo://docs/", "tavo://schemas/")):
            uris.append(uri)
    return uris


def call_has_result(call: dict[str, Any]) -> bool:
    return isinstance(call, dict) and isinstance(call.get("result"), dict)


def summarize_surface(result: dict[str, Any]) -> dict[str, Any]:
    calls = result.get("calls", {})
    initialize = calls.get("initialize", {})
    tools = ((calls.get("tools/list", {}).get("result") or {}).get("tools") or [])
    resources = ((calls.get("resources/list", {}).get("result") or {}).get("resources") or [])
    templates = ((calls.get("resources/templates/list", {}).get("result") or {}).get("resourceTemplates") or [])
    prompts = ((calls.get("prompts/list", {}).get("result") or {}).get("prompts") or [])
    docs_read = {
        uri: "ok" if call_has_result(call) else "error"
        for uri, call in sorted((result.get("resource_reads") or {}).items())
    }
    server_info = (initialize.get("result") or {}).get("serverInfo") if call_has_result(initialize) else None
    negotiated_protocol = (initialize.get("result") or {}).get("protocolVersion") if call_has_result(initialize) else None
    status_call = result.get("status_tool_call") or {}
    return {
        "serverInfo": server_info or {},
        "requestedProtocolVersion": result.get("requested_protocol_version", ""),
        "negotiatedProtocolVersion": negotiated_protocol or "",
        "toolCount": len(tools),
        "resourceCount": len(resources),
        "resourceTemplateCount": len(templates),
        "promptCount": len(prompts),
        "failedCalls": sorted(method for method, call in calls.items() if not call_has_result(call)),
        "failedResourceReads": sorted(uri for uri, status in docs_read.items() if status == "error"),
        "statusToolCallOk": call_has_result(status_call) and not status_call["result"].get("isError"),
        "docReadStatus": docs_read,
    }


def strict_failures(result: dict[str, Any], include_runtime: bool = True) -> list[str]:
    failures = [
        f"call:{method}"
        for method in READ_METHODS
        if not call_has_result((result.get("calls") or {}).get(method, {}))
    ]
    failures.extend(
        f"resource:{uri}"
        for uri, call in sorted((result.get("resource_reads") or {}).items())
        if not call_has_result(call)
    )
    status = result.get("status_tool_call") or {}
    if include_runtime and (not call_has_result(status) or status["result"].get("isError")):
        failures.append("tool:tavo_status")
    return failures


def capture_surface(client: McpClient, include_runtime: bool = False) -> dict[str, Any]:
    result: dict[str, Any] = {
        "dumped_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "requested_protocol_version": REQUESTED_PROTOCOL_VERSION,
        "endpoint": redact_endpoint(client.url, client.authorization),
        "calls": {},
        "resource_reads": {},
        "status_tool_call": {},
    }

    try:
        result["calls"]["initialize"] = client.initialize()
    except ValueError as exc:
        result["calls"]["initialize"] = {"error": str(exc)}
    if call_has_result(result["calls"]["initialize"]):
        for method, collection in COLLECTIONS.items():
            try:
                result["calls"][method] = client.list_all(method, collection)
            except ValueError as exc:
                result["calls"][method] = {"error": str(exc)}

        listed_uris = resource_uris_from_list(result["calls"]["resources/list"], include_runtime)
        uris_to_read = dict.fromkeys([*DOC_RESOURCES, *listed_uris] if include_runtime else listed_uris)
        for uri in uris_to_read:
            try:
                response = client.request("resources/read", {"uri": uri})
                if call_has_result(response) and not isinstance(response["result"].get("contents"), list):
                    raise ValueError("MCP resources/read returned invalid contents")
                result["resource_reads"][uri] = response
            except ValueError as exc:
                result["resource_reads"][uri] = {"error": str(exc)}

    if include_runtime and call_has_result(result["calls"]["initialize"]):
        try:
            result["status_tool_call"] = client.request("tools/call", {"name": "tavo_status", "arguments": {}})
        except ValueError as exc:
            result["status_tool_call"] = {"error": str(exc)}

    result["summary"] = summarize_surface(result)
    return redact_credentials(result, client.authorization, client.session_id)


def main() -> int:
    parser = argparse.ArgumentParser(description="Dump read-only public Tavo MCP surface metadata by default.")
    parser.add_argument("--endpoint-json", default="")
    parser.add_argument("--url", default="", help="Tavo endpoint. Defaults to TAVO_MCP_URL.")
    parser.add_argument("--auth", help="Legacy option. Prefer TAVO_MCP_AUTH to keep credentials out of arguments.")
    parser.add_argument("--output", default="")
    parser.add_argument("--require-initialize", action="store_true", help="Compatibility option. Initialization is always required.")
    parser.add_argument("--require-tools-list", action="store_true")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--strict-public", action="store_true", help="Require successful initialization, complete lists and all selected public resources.")
    mode.add_argument("--strict", action="store_true", help="Run the historical host validation gate, including private runtime data and tavo_status.")
    args = parser.parse_args()

    url, auth = resolve_endpoint(args.url, args.auth, args.endpoint_json)
    if not url:
        print("No MCP URL found. Provide --url, TAVO_MCP_URL, or --endpoint-json.", file=sys.stderr)
        return 2
    try:
        client = McpClient(url, auth, timeout=20)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2

    output_dir = Path(args.output).expanduser() if args.output else Path(tempfile.mkdtemp(prefix="tavo-mcp-surface-"))
    output_dir.mkdir(parents=True, exist_ok=True)
    result = capture_surface(client, include_runtime=args.strict)
    output_path = output_dir / "mcp_surface.json"
    output_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"mcp_surface={output_path}")

    required_methods = {"initialize"}
    if args.require_tools_list:
        required_methods.add("tools/list")
    failed_required = [method for method in sorted(required_methods) if not call_has_result(result["calls"].get(method, {}))]
    if failed_required:
        print(f"required MCP calls failed: {', '.join(failed_required)}", file=sys.stderr)
        return 1
    if args.strict_public or args.strict:
        failures = strict_failures(result, include_runtime=args.strict)
        if failures:
            print(f"strict MCP gate failed: {', '.join(failures)}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
