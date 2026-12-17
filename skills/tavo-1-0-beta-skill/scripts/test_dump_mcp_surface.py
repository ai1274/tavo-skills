#!/usr/bin/env python3
"""Offline tests for direct HTTP discovery and the Tavo MCP surface gates."""

from __future__ import annotations

import json
import os
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch

import dump_mcp_surface as surface
from tavo_mcp_client import McpClient, main as client_main, resolve_endpoint, rpc


def complete_result() -> dict:
    calls = {method: {"result": {}} for method in surface.READ_METHODS}
    calls["initialize"] = {
        "result": {
            "protocolVersion": surface.REQUESTED_PROTOCOL_VERSION,
            "serverInfo": {"name": "tavo", "version": "0.92.0"},
        }
    }
    return {
        "requested_protocol_version": surface.REQUESTED_PROTOCOL_VERSION,
        "calls": calls,
        "resource_reads": {"tavo://docs/plugins": {"result": {"contents": []}}},
        "status_tool_call": {"result": {"content": []}},
    }


class StrictGateTests(unittest.TestCase):
    def test_complete_gate_has_no_failures(self) -> None:
        result = complete_result()
        self.assertEqual(surface.strict_failures(result, include_runtime=True), [])
        summary = surface.summarize_surface(result)
        self.assertEqual(summary["requestedProtocolVersion"], "2025-06-18")
        self.assertEqual(summary["negotiatedProtocolVersion"], "2025-06-18")
        self.assertTrue(summary["statusToolCallOk"])

    def test_prompts_list_is_required(self) -> None:
        result = complete_result()
        result["calls"]["prompts/list"] = {"error": "unavailable"}
        self.assertIn("call:prompts/list", surface.strict_failures(result, include_runtime=False))

    def test_resource_failure_is_required(self) -> None:
        result = complete_result()
        result["resource_reads"]["tavo://docs/plugins"] = {"error": "missing"}
        self.assertIn("resource:tavo://docs/plugins", surface.strict_failures(result, include_runtime=False))

    def test_status_tool_call_is_required(self) -> None:
        result = complete_result()
        result["status_tool_call"] = {"result": {"isError": True}}
        self.assertIn("tool:tavo_status", surface.strict_failures(result, include_runtime=True))
        self.assertEqual(surface.strict_failures(result, include_runtime=False), [])

    def test_environment_credentials_stay_bound_to_the_environment_url(self) -> None:
        source_url = "http://127.0.0.1:7000/mcp"
        with patch.dict(os.environ, {"TAVO_MCP_URL": source_url, "TAVO_MCP_AUTH": "test-auth"}):
            self.assertEqual(resolve_endpoint("", None, ""), (source_url, "test-auth"))
            self.assertEqual(resolve_endpoint("http://127.0.0.1:7001/mcp", None, ""), ("http://127.0.0.1:7001/mcp", ""))

    def test_endpoint_file_does_not_inherit_unbound_environment_auth(self) -> None:
        url = "http://127.0.0.1:7000/mcp"
        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, {"TAVO_MCP_AUTH": "test-auth"}, clear=True):
            endpoint = Path(directory) / "endpoint.json"
            endpoint.write_text(json.dumps({"url": url}), encoding="utf-8")
            self.assertEqual(resolve_endpoint("", None, str(endpoint)), (url, ""))
            self.assertEqual(resolve_endpoint(url, None, ""), (url, "test-auth"))


class DirectHttpTests(unittest.TestCase):
    token = "test-auth-only"
    session_id = "test-session-only"
    public_uris = ("tavo://capabilities", "tavo://docs/plugins", "tavo://schemas/plugin")

    def setUp(self) -> None:
        requests = self.requests = []
        test = self

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self) -> None:
                body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                requests.append((self.path, body, self.headers))
                method = body["method"]
                if self.path == "/redirect":
                    self.send_response(307)
                    self.send_header("Location", "/different-endpoint")
                    self.end_headers()
                    return
                if method == "notifications/initialized":
                    self.send_response(202)
                    self.end_headers()
                    return
                if method == "initialize":
                    response = {
                        "protocolVersion": "2025-11-25",
                        "serverInfo": {"name": "tavo", "version": "1.15.0"},
                        "capabilities": {},
                    }
                elif method == "tools/list":
                    cursor = body.get("params", {}).get("cursor")
                    response = {"tools": [{"name": "second" if cursor else "first"}]}
                    if not cursor or self.path == "/repeated-cursor":
                        response["nextCursor"] = "page-two"
                elif method == "resources/list":
                    response = {"resources": [
                        {"uri": uri} for uri in (*test.public_uris, "tavo://runtime", "tavo://current-chat", "other://docs/plugins")
                    ]}
                elif method == "resources/templates/list":
                    response = {"resourceTemplates": []}
                elif method == "prompts/list":
                    response = {"prompts": []}
                elif method == "resources/read":
                    response = {"contents": [{
                        "uri": body["params"]["uri"],
                        "text": f"Example reflection {test.token} {test.session_id}",
                    }]}
                elif method == "tools/call" and self.path == "/tool-error":
                    response = {"content": [], "isError": True}
                else:
                    response = {"content": []}

                message = {"jsonrpc": "2.0", "id": body["id"], "result": response}
                self.send_response(200)
                if method == "initialize":
                    self.send_header("Mcp-Session-Id", test.session_id)
                    self.send_header("Content-Type", "text/event-stream")
                    notification = '{"jsonrpc":"2.0","method":"notifications/message"}'
                    split_message = json.dumps(message).replace(', "result":', ',\ndata: "result":')
                    encoded = f": ping\n\ndata: {notification}\n\nevent: message\ndata: {split_message}\n\n".encode()
                else:
                    self.send_header("Content-Type", "application/json")
                    encoded = json.dumps(message).encode()
                self.end_headers()
                self.wfile.write(encoded)

            def log_message(self, format, *args):
                pass

        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{server.server_port}"
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(server.server_close)
        self.addCleanup(thread.join)
        self.addCleanup(server.shutdown)

    def test_public_capture_negotiates_session_and_paginates(self) -> None:
        result = surface.capture_surface(McpClient(self.url + "/mcp", self.token))
        self.assertEqual(surface.strict_failures(result, include_runtime=False), [])
        self.assertEqual(result["summary"]["serverInfo"]["version"], "1.15.0")
        self.assertEqual(result["summary"]["negotiatedProtocolVersion"], "2025-11-25")
        self.assertEqual(result["summary"]["toolCount"], 2)
        self.assertEqual(tuple(result["resource_reads"]), self.public_uris)
        self.assertFalse(result["status_tool_call"])
        self.assertNotIn(self.token, json.dumps(result))
        self.assertNotIn(self.session_id, json.dumps(result))

        init, notify, first_page, second_page = self.requests[:4]
        self.assertEqual(init[1]["method"], "initialize")
        self.assertEqual(init[1]["params"]["protocolVersion"], "2025-06-18")
        self.assertNotIn("Mcp-Session-Id", init[2])
        self.assertEqual(init[2]["Authorization"], f"Bearer {self.token}")
        self.assertEqual(init[2]["Accept"], "application/json, text/event-stream")
        self.assertEqual(notify[1]["method"], "notifications/initialized")
        self.assertNotIn("id", notify[1])
        self.assertEqual(first_page[1]["method"], "tools/list")
        self.assertEqual(second_page[1]["params"], {"cursor": "page-two"})
        for _, _, headers in self.requests[1:]:
            self.assertEqual(headers["MCP-Protocol-Version"], "2025-11-25")
            self.assertEqual(headers["Mcp-Session-Id"], self.session_id)
        self.assertTrue(all(body["method"] != "tools/call" for _, body, _ in self.requests))

    def test_repeated_cursor_is_a_gate_failure(self) -> None:
        result = surface.capture_surface(McpClient(self.url + "/repeated-cursor", self.token))
        self.assertIn("call:tools/list", surface.strict_failures(result, include_runtime=False))
        self.assertIn("repeated cursor", result["calls"]["tools/list"]["error"])

    def test_redirect_preserves_endpoint_boundary(self) -> None:
        result = surface.capture_surface(McpClient(self.url + "/redirect", self.token))
        self.assertEqual(result["calls"]["initialize"], {"error": "MCP HTTP 307"})
        self.assertEqual([path for path, _, _ in self.requests], ["/redirect"])

    def test_cli_exit_status_reflects_tool_error(self) -> None:
        for path, expected in (("/mcp", 0), ("/tool-error", 1)):
            with self.subTest(path=path), patch.dict(os.environ, {"TAVO_MCP_URL": self.url + path}, clear=True):
                with patch("sys.argv", ["client", "--tool", "tavo_app_version"]), patch("builtins.print") as output:
                    status = client_main()
                response = json.loads(output.call_args.args[0])
                self.assertEqual(response["result"].get("isError", False), path == "/tool-error")
                self.assertEqual(status, expected)

    def test_client_cli_path_initializes_before_tool_call(self) -> None:
        result = rpc(self.url + "/mcp", self.token, "tools/call", {"name": "tavo_app_version", "arguments": {}})
        self.assertEqual(result["result"], {"content": []})
        self.assertEqual([body["method"] for _, body, _ in self.requests], [
            "initialize", "notifications/initialized", "tools/call",
        ])


if __name__ == "__main__":
    unittest.main()
