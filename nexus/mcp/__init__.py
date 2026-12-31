"""MCP Tool Bridge — JSON-RPC 2.0 tool discovery and safe registration."""

from .core import (  # noqa: F401
    MCPClient,
    MCPConfig,
    MCPServerSpec,
    MCPTool,
    classify_risk,
    load_config,
    register_mcp_tools,
)

__all__ = ["MCPClient", "MCPConfig", "MCPServerSpec", "MCPTool", "classify_risk",
           "load_config", "register_mcp_tools"]
