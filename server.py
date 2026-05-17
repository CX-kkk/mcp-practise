import sys
# Add custom vendor package path into Python sys.path
# This allows mayapy to find MCP and all installed dependencies
# without needing to set PYTHONPATH manually every time
sys.path.insert(0, r"D:\my_code\python_vendor\maya2024")

# Import FastMCP
# FastMCP is a high-level MCP server framework
# that makes it easy to register tools/resources/prompts
from mcp.server.fastmcp import FastMCP

import maya.standalone
maya.standalone.initialize(name='python')

import maya.cmds as cmds

# Create MCP server instance
# "Demo" is the server name shown in MCP Inspector
mcp = FastMCP("Demo")

# Register a MCP tool
# This tool returns the currently opened Maya scene path
@mcp.tool()
def get_current_scene() -> str:
    """Get the current Maya scene path. Fake example for learning."""
    return cmds.file(query=True, sceneName=True)


# Register another MCP tool
# This tool lists all referenced files in the Maya scene
@mcp.tool()
def list_references() -> list[str]:
    """List Maya references. Fake example for learning."""
    refs = cmds.file(q=True, reference=True)
    return refs if refs else []


if __name__ == "__main__":
    mcp.run()