"""Run the real Veritas stdio MCP server and retrieve its read-only report."""
import argparse
import asyncio
import json
import re
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from .consume import consume
from .hermes_command import CHAINS

async def verify(server_path, tx_hash, chain="robinhood"):
    if chain not in CHAINS or not re.fullmatch(r"0x[0-9a-fA-F]{64}", tx_hash):
        raise ValueError("Unsupported chain or invalid transaction hash")
    server_path = Path(server_path).resolve(strict=True)
    if server_path.name != "mcp_server.py":
        raise ValueError("Pass the mcp_server.py from a trusted Veritas checkout")
    params = StdioServerParameters(command=sys.executable, args=[str(server_path)], cwd=str(server_path.parent))
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            result = await asyncio.wait_for(session.call_tool(
                "verify_onchain_transaction",
                arguments={"tx_hash": tx_hash.lower(), "chain": chain},
            ), timeout=90)
            if result.isError:
                raise RuntimeError("MCP tool returned an error")
            structured = result.structuredContent
            if isinstance(structured, dict) and "verdict" in structured:
                return structured
            for item in result.content:
                if getattr(item, "type", None) == "text":
                    value = json.loads(item.text)
                    if isinstance(value, dict) and "verdict" in value:
                        return value
            raise ValueError("No evidence report returned by MCP tool")

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--server", required=True, type=Path)
    p.add_argument("tx_hash")
    p.add_argument("--chain", default="robinhood", choices=sorted(CHAINS))
    p.add_argument("--summary", action="store_true")
    a = p.parse_args()
    report = asyncio.run(verify(a.server, a.tx_hash, a.chain))
    print(json.dumps(consume(report) if a.summary else report, indent=2))

if __name__ == "__main__":
    main()
