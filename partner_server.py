# partner_server.py  (sample data only)
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("partner-desk")

PARTNERS = {
    "EH001": {"name": "Al Noor Exchange", "status": "Live", "country": "UAE"},
    "EH002": {"name": "Gulf Star Exchange", "status": "Onboarding", "country": "UAE"},
    "EH003": {"name": "Desert Rose Exchange", "status": "Suspended", "country": "UAE"},
}
FX_RATES = {("AED", "PKR"): 76.10, ("AED", "INR"): 22.70}  # sample numbers

@mcp.tool()
def get_partner_status(partner_id: str) -> str:
    """Look up an exchange-house partner by ID (e.g. EH001) and return its status."""
    p = PARTNERS.get(partner_id.upper())
    if p is None:
        return f"No partner found with ID {partner_id}"
    return f"{p['name']} ({partner_id.upper()}) is {p['status']} in {p['country']}"

@mcp.tool()
def convert_currency(amount: float, from_ccy: str, to_ccy: str) -> str:
    """Convert an amount between two currencies using today's sample rate."""
    rate = FX_RATES.get((from_ccy.upper(), to_ccy.upper()))
    if rate is None:
        return f"No rate available for {from_ccy} to {to_ccy}"
    return f"{amount:,.2f} {from_ccy.upper()} = {amount * rate:,.2f} {to_ccy.upper()} (rate {rate})"

@mcp.resource("policy://partner-onboarding")
def onboarding_policy() -> str:
    """Partner onboarding checklist."""
    return "1. Trade license verified  2. KYC on owners  3. API keys issued  4. Test transactions passed"

@mcp.tool()
def list_partners_by_status(status: str) -> str:
    """List all partners with a given status: Live, Onboarding or Suspended."""
    matches = []
    for pid, p in PARTNERS.items():
        if p["status"].lower() == status.lower():
            matches.append(f"{p['name']} ({pid})")
    if not matches:
        return f"No partners with status {status}"
    return ", ".join(matches)



if __name__ == "__main__":
    mcp.run()