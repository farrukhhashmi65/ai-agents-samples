# test_client.py - pretends to be an AI app connecting to your server
import asyncio
from mcp import Client
from partner_server import mcp

async def main():
    async with Client(mcp) as client:
        print("Tools the AI would see:")
        tools = await client.list_tools()
        for t in tools.tools:
            print("-", t.name, ":", t.description)

        print("\nCalling a tool:")
        r = await client.call_tool("get_partner_status", {"partner_id": "EH001"})
        print(r.content[0].text)

asyncio.run(main())