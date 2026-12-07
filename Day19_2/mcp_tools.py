import sys
from pathlib import Path
from langchain_mcp_adapters.client import MultiServerMCPClient

SERVER = Path(__file__).parent / "server.py"

client = MultiServerMCPClient({
    "time_server": {
        "transport": "stdio",
        "command": sys.executable,
        "args": [str(SERVER)],
    }
})