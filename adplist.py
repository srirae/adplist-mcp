from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP
from tools.adplist import get_mentors_specific_company 

mcp = FastMCP("Adplist")

@mcp.tool(name = "mentors_from_company", description = "Fetches a list of mentors from a specific company")
async def fetch_company_mentor(name: str) -> str:
    result = await get_mentors_specific_company(name)
    return result

if __name__ == "__main__":
    mcp.run()