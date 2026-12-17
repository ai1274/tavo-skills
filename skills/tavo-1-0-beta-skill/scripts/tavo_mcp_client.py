#!/usr/bin/env python3
"""Small JSON-RPC client for the Tavo MCP server."""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request
from http.client import HTTPResponse
from pathlib import Path
from typing import Any
from urllib.error import HTTPError
from urllib.parse import urlsplit


REQUESTED_PROTOCOL_VERSION = "2025-06-18"
SUPPORTED_PROTOCOL_VERSIONS = {"2024-11-05", "2025-03-26", "2025-06-18", "2025-11-25"}
INITIALIZE_PARAMS = {
    "protocolVersion": REQUESTED_PROTOCOL_VERSION,
    "capabilities": {},
    "clientInfo": {"name": "codex-tavo-mcp-client", "version": "0.2"},
}


class NoRedirects(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class McpClient:
    def __init__(self, url: str, auth: str, timeout: int = 30):
        endpoint = urlsplit(url)
        if endpoint.scheme not in {"http", "https"} or not endpoint.hostname or endpoint.username is not None:
            raise ValueError("MCP endpoint must be an HTTP(S) URL without user credentials")
        self.url = url
        self.authorization = auth if not auth or auth.lower().startswith("bearer ") else f"Bearer {auth}"
        token = self.authorization.partition(" ")[2]
        if self.authorization and (not token or any(not "!" <= char <= "~" for char in token)):
            raise ValueError("MCP Bearer token contains invalid characters")
        self.timeout = timeout
        self.protocol_version = ""
        self.session_id = ""
        self.next_id = 1
        self.opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirects())

    def initialize(self, params: dict[str, Any] | None = None) -> dict[str, Any]:
        response = self.request("initialize", params or INITIALIZE_PARAMS)
        if "result" not in response:
            return response
        result = response["result"]
        protocol_version = result.get("protocolVersion")
        if not isinstance(protocol_version, str) or protocol_version not in SUPPORTED_PROTOCOL_VERSIONS:
            raise ValueError("MCP negotiated an unsupported protocol version")
        server_info = result.get("serverInfo")
        if not isinstance(server_info, dict) or any(not isinstance(server_info.get(key), str) or not server_info[key] for key in ("name", "version")):
            raise ValueError("MCP initialize response lacks server name or version")
        self.protocol_version = protocol_version
        self.request("notifications/initialized", {})
        return response

    def request(self, method: str, params: dict[str, Any]) -> dict[str, Any]:
        headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
        if self.authorization:
            headers["Authorization"] = self.authorization
        if self.protocol_version:
            headers["MCP-Protocol-Version"] = self.protocol_version
        if self.session_id:
            headers["Mcp-Session-Id"] = self.session_id
        payload = {"jsonrpc": "2.0", "method": method, "params": params}
        if not method.startswith("notifications/"):
            payload["id"] = self.next_id
            self.next_id += 1
        request = urllib.request.Request(self.url, json.dumps(payload).encode("utf-8"), headers, method="POST")
        try:
            with self.opener.open(request, timeout=self.timeout) as response:
                if "id" not in payload:
                    return {}
                if method == "initialize":
                    self.session_id = response.headers.get("Mcp-Session-Id", "")
                    if any(not "!" <= char <= "~" for char in self.session_id):
                        raise ValueError("MCP returned an invalid session ID")
                return read_response(response, payload["id"])
        except HTTPError as exc:
            exc.close()
            raise ValueError(f"MCP HTTP {exc.code}") from None
        except OSError:
            raise ValueError("MCP HTTP connection or read failed") from None

    def list_all(self, method: str, collection: str) -> dict[str, Any]:
        response = self.request(method, {})
        if "result" not in response:
            return response
        result = response["result"]
        items = []
        cursors = set()
        while True:
            page = result.get(collection)
            if not isinstance(page, list) or any(not isinstance(item, dict) for item in page):
                raise ValueError(f"MCP {method} returned an invalid {collection} list")
            items.extend(page)
            cursor = result.get("nextCursor")
            if cursor is None:
                break
            if not isinstance(cursor, str) or cursor in cursors:
                raise ValueError(f"MCP {method} returned an invalid or repeated cursor")
            cursors.add(cursor)
            next_page = self.request(method, {"cursor": cursor})
            if "result" not in next_page:
                return next_page
            result = next_page["result"]
        response["result"].pop("nextCursor", None)
        response["result"][collection] = items
        return response


def read_response(response: HTTPResponse, request_id: int) -> dict[str, Any]:
    if response.headers.get_content_type() == "text/event-stream":
        data = []
        for line in response:
            line = line.decode("utf-8").rstrip("\r\n")
            if line.startswith("data:"):
                data.append(line[5:].removeprefix(" "))
            elif not line and data:
                message = json.loads("\n".join(data))
                if isinstance(message, dict) and type(message.get("id")) is int and message["id"] == request_id:
                    break
                data.clear()
        else:
            raise ValueError("MCP SSE stream ended before the requested response")
    else:
        message = json.load(response)
    if (
        not isinstance(message, dict)
        or message.get("jsonrpc") != "2.0"
        or type(message.get("id")) is not int
        or message["id"] != request_id
        or ("result" in message) == ("error" in message)
        or not isinstance(message.get("result", message.get("error")), dict)
    ):
        raise ValueError("MCP returned an invalid or mismatched JSON-RPC response")
    return message


def load_endpoint(path: str) -> dict[str, str]:
    if not path:
        return {}
    p = Path(path).expanduser()
    if not p.is_file():
        return {}
    data = json.loads(p.read_text(encoding="utf-8"))
    return {
        "url": data.get("url") or data.get("lan_url") or data.get("local_url") or "",
        "auth": data.get("auth") or data.get("authorization") or data.get("token") or "",
    }


def resolve_endpoint(url: str, auth: str | None, endpoint_path: str) -> tuple[str, str]:
    endpoint = load_endpoint(endpoint_path)
    environment_url = os.environ.get("TAVO_MCP_URL", "")
    url = url or environment_url
    if auth is None and url and (not environment_url or url == environment_url):
        auth = os.environ.get("TAVO_MCP_AUTH")
    url = url or endpoint.get("url", "")
    if auth is None and url == endpoint.get("url"):
        auth = endpoint.get("auth")
    return url, auth or ""


def rpc(url: str, auth: str, method: str, params: dict[str, Any], request_id: int = 1) -> dict[str, Any]:
    client = McpClient(url, auth)
    client.next_id = request_id
    initialized = client.initialize(params if method == "initialize" else None)
    response = initialized if method == "initialize" or "error" in initialized else client.request(method, params)
    return redact_credentials(response, client.authorization, client.session_id)


def redact_credentials(value: Any, authorization: str, session_id: str) -> Any:
    if isinstance(value, str):
        for secret in (authorization, authorization.partition(" ")[2], session_id):
            if secret:
                value = value.replace(secret, "<redacted>")
        return value
    if isinstance(value, dict):
        return {
            redact_credentials(key, authorization, session_id): redact_credentials(item, authorization, session_id)
            for key, item in value.items()
        }
    if isinstance(value, list):
        return [redact_credentials(item, authorization, session_id) for item in value]
    return value


def redact(value: Any) -> Any:
    if isinstance(value, dict):
        result = {}
        for key, item in value.items():
            if key.lower() in {"authorization", "auth", "token", "bearer", "api_key", "apikey"}:
                result[key] = "<redacted>"
            else:
                result[key] = redact(item)
        return result
    if isinstance(value, list):
        return [redact(item) for item in value]
    if isinstance(value, str) and value.lower().startswith("bearer "):
        return "Bearer <redacted>"
    return value


def main() -> int:
    parser = argparse.ArgumentParser(description="Call Tavo MCP JSON-RPC.")
    parser.add_argument("--endpoint-json", default="")
    parser.add_argument("--url", default="", help="Tavo endpoint. Defaults to TAVO_MCP_URL.")
    parser.add_argument("--auth", help="Legacy option. Prefer TAVO_MCP_AUTH to keep credentials out of arguments.")
    parser.add_argument("--method", default="initialize")
    parser.add_argument("--params-json", default="")
    parser.add_argument("--tool", default="", help="Call a Tavo tool through JSON-RPC tools/call.")
    parser.add_argument("--arguments-json", default="{}", help="Arguments for --tool.")
    parser.add_argument("--output", default="")
    parser.add_argument("--raw", action="store_true", help="Bypass general output redaction. Transport credentials are still redacted.")
    args = parser.parse_args()

    url, auth = resolve_endpoint(args.url, args.auth, args.endpoint_json)
    if not url:
        print("No MCP URL found. Provide --url, TAVO_MCP_URL, or --endpoint-json.", file=sys.stderr)
        return 2

    if args.tool:
        method = "tools/call"
        params = {"name": args.tool, "arguments": json.loads(args.arguments_json)}
    else:
        method = args.method
        params = json.loads(args.params_json) if args.params_json else {}
    try:
        result = rpc(url, auth, method, params)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    output = result if args.raw else redact(result)
    text = json.dumps(output, ensure_ascii=False, indent=2)
    if args.output:
        path = Path(args.output).expanduser()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text + "\n", encoding="utf-8")
    print(text)
    if "error" in result or (method == "tools/call" and result["result"].get("isError")):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
