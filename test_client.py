# test_client.py - tests every tool and the resource
import asyncio
from mcp import Client
from partner_server import mcp

async def main():
    async with Client(mcp) as client:
        tools = await client.list_tools()
        print(f"The server has {len(tools.tools)} tools:")
        for t in tools.tools:
            print("-", t.name, ":", t.description)
        print()

        r = await client.call_tool("get_partner_status", {"partner_id": "EH001"})
        print("1.", r.content[0].text)

        r = await client.call_tool("convert_currency", {"amount": 500, "from_ccy": "AED", "to_ccy": "INR"})
        print("2.", r.content[0].text)

        r = await client.call_tool("get_partner_status", {"partner_id": "EH009"})
        print("3.", r.content[0].text)

        res = await client.read_resource("policy://partner-onboarding")
        print("4.", res.contents[0].text)

        r = await client.call_tool("list_partners_by_status", {"status": "Live"})
        print("5.", r.content[0].text)

asyncio.run(main())