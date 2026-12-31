"""Minimal Model Context Protocol (MCP) stdio client with risk-class bridging.

MCP servers speak JSON-RPC 2.0 over newline-delimited JSON on stdin/stdout.
This module intentionally implements *only* the tool-discovery and tool-call
surface (``initialize``, ``tools/list``, ``tools/call``), maps each remote tool
to the existing ``ToolSpec`` / ``Risk`` model, and never bypasses the approval
gate. A server that fails health checks is skipped with a warning; nothing in
Nexus enables MCP unless ``.nexus/mcp.yaml`` exists and lists servers.
"""

from __future__ import annotations

import json
import os
import subprocess
import threading
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None  # type: ignore[assignment]

DANGEROUS_HINTS = ("delete", "drop", "exec", "shell", "sudo", "kill", "rm", "format", "deploy", "push")
WRITE_HINTS = ("write", "create", "update", "edit", "send", "post", "put", "patch", "set", "install")


@dataclass(frozen=True)
class MCPServerSpec:
    name: str
    command: str
    args: list[str] = field(default_factory=list)
    env: dict[str, str] = field(default_factory=dict)
    risk_override: str = ""
    enabled: bool = True
    timeout: float = 10.0

    @classmethod
    def from_dict(cls, name: str, data: dict[str, Any]) -> "MCPServerSpec":
        return cls(
            name=name,
            command=str(data.get("command", "")),
            args=[str(a) for a in (data.get("args") or [])],
            env={str(k): str(v) for k, v in (data.get("env") or {}).items()},
            risk_override=str(data.get("risk") or ""),
            enabled=bool(data.get("enabled", True)),
            timeout=float(data.get("timeout") or 10.0),
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class MCPConfig:
    servers: list[MCPServerSpec] = field(default_factory=list)

    @classmethod
    def from_yaml(cls, path: Path) -> "MCPConfig":
        if not path.is_file() or yaml is None:
            return cls()
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        raw = data.get("servers") or {}
        if isinstance(raw, list):
            entries = [(str(s.get("name", f"server-{i}")), s) for i, s in enumerate(raw)
                       if isinstance(s, dict)]
        elif isinstance(raw, dict):
            entries = [(str(k), v if isinstance(v, dict) else {}) for k, v in raw.items()]
        else:
            entries = []
        return cls([MCPServerSpec.from_dict(name, spec) for name, spec in entries])

    def to_dict(self) -> dict[str, Any]:
        return {"servers": [s.to_dict() for s in self.servers]}


@dataclass(frozen=True)
class MCPTool:
    name: str
    description: str
    input_schema: dict[str, Any]
    server: str
    risk: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def classify_risk(name: str, description: str, override: str = "") -> str:
    """Map a remote tool to Nexus' read / write / danger risk classes."""
    if override in {"read", "write", "danger"}:
        return override
    blob = f"{name} {description}".lower()
    if any(h in blob for h in DANGEROUS_HINTS):
        return "danger"
    if any(h in blob for h in WRITE_HINTS):
        return "write"
    return "read"


class MCPClient:
    """One long-lived stdio JSON-RPC subprocess."""

    def __init__(self, spec: MCPServerSpec):
        self.spec = spec
        self._proc: subprocess.Popen[str] | None = None
        self._id = 0
        self._lock = threading.RLock()

    def _send(self, method: str, params: dict[str, Any] | None = None,
              *, notification: bool = False) -> dict[str, Any]:
        with self._lock:
            if self._proc is None or self._proc.poll() is not None:
                self.start()
            assert self._proc is not None and self._proc.stdin is not None and self._proc.stdout is not None
            payload: dict[str, Any] = {"jsonrpc": "2.0", "method": method}
            if not notification:
                self._id += 1
                payload["id"] = self._id
            if params is not None:
                payload["params"] = params
            self._proc.stdin.write(json.dumps(payload, ensure_ascii=False) + "\n")
            self._proc.stdin.flush()
            if notification:
                return {}
            deadline = time.monotonic() + self.spec.timeout
            while True:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise TimeoutError(f"{self.spec.name}: {method} timed out")
                line = self._proc.stdout.readline()
                if not line:
                    raise RuntimeError(f"{self.spec.name}: server closed stdout")
                try:
                    msg = json.loads(line)
                except ValueError:
                    continue
                if msg.get("id") != payload["id"]:
                    continue
                if "error" in msg:
                    raise RuntimeError(f"{self.spec.name}: {msg['error']}")
                return msg.get("result") or {}

    def start(self) -> dict[str, Any]:
        env = {**os.environ, **self.spec.env}
        try:
            self._proc = subprocess.Popen(
                [self.spec.command, *self.spec.args],
                stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                text=True, bufsize=1, env=env,
            )
        except OSError as exc:
            raise RuntimeError(f"{self.spec.name}: cannot start '{self.spec.command}': {exc}") from exc
        return self._send("initialize", {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {"name": "nexus-agent", "version": "0.4.0"},
        }, notification=False)

    def tools(self) -> list[MCPTool]:
        result = self._send("tools/list")
        out: list[MCPTool] = []
        for item in result.get("tools") or []:
            name = str(item.get("name") or "")
            if not name:
                continue
            desc = str(item.get("description") or "")
            out.append(MCPTool(
                name=f"mcp_{self.spec.name}_{name}",
                description=desc,
                input_schema=dict(item.get("inputSchema") or {"type": "object", "properties": {}}),
                server=self.spec.name,
                risk=classify_risk(name, desc, self.spec.risk_override),
            ))
        return out

    def call_tool(self, tool_name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        # tool_name is the qualified name; extract the server-side name
        prefix = f"mcp_{self.spec.name}_"
        raw_name = tool_name[len(prefix):] if tool_name.startswith(prefix) else tool_name
        return self._send("tools/call", {"name": raw_name, "arguments": arguments})

    def close(self) -> None:
        with self._lock:
            if self._proc is not None:
                try:
                    self._proc.terminate()
                    self._proc.wait(timeout=2)
                except (OSError, subprocess.TimeoutExpired):
                    try:
                        self._proc.kill()
                    except OSError:
                        pass
                self._proc = None


def load_config(workspace: Path) -> MCPConfig:
    return MCPConfig.from_yaml(Path(workspace) / ".nexus" / "mcp.yaml")


def register_mcp_tools(registry: Any, workspace: Path) -> list[MCPTool]:
    """Discover and register remote tools into an existing ``ToolRegistry``.

    Errors are collected as warnings and never crash agent startup.
    """
    from ..types import Risk

    cfg = load_config(workspace)
    discovered: list[MCPTool] = []
    for spec in cfg.servers:
        if not spec.enabled or not spec.command:
            continue
        client = MCPClient(spec)
        try:
            for tool in client.tools():
                discovered.append(tool)
                registry.register(
                    tool.name,
                    tool.description[:400] or f"MCP tool {tool.name}",
                    tool.input_schema,
                    lambda args, _s=spec, _n=tool.name: _call_remote(_s, _n, args),
                    risk=Risk(tool.risk),
                )
        except (OSError, RuntimeError, TimeoutError, ValueError):
            continue
        finally:
            # Keep the process alive only while needed; discovery is stateless here.
            client.close()
    return discovered


def _call_remote(spec: MCPServerSpec, tool_name: str, arguments: dict[str, Any]) -> str:
    """Create a short-lived client for one tool call and return JSON text."""
    client = MCPClient(spec)
    try:
        return json.dumps(client.call_tool(tool_name, arguments), ensure_ascii=False)
    finally:
        client.close()


def _host_allowed(host: str, allow: list[str]) -> bool:
    import fnmatch
    return any(fnmatch.fnmatch(host.lower(), pattern.lower()) for pattern in allow)
