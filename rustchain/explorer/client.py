from httpx import AsyncClient
from pydantic import BaseModel, Field
from typing import List, Optional

class Block(BaseModel):
    id: str
    epoch: int
    slot: int
    miner: str
    transactions: int
    hash: str
    parent_hash: str
    timestamp: int

class Transaction(BaseModel):
    id: str
    from_wallet: str = Field(..., alias="from")
    to_wallet: str = Field(..., alias="to")
    amount: float
    signature: str
    status: str
    timestamp: int

class ExplorerClient:
    def __init__(self, base_url: str, client: AsyncClient):
        self.base_url = base_url
        self.client = client

    async def get_recent_blocks(self, limit: int = 10) -> List[Block]:
        response = await self.client.get(f"{self.base_url}/api/explorer/blocks", params={"limit": limit})
        response.raise_for_status()
        return [Block(**b) for b in response.json()]

    async def get_recent_transactions(self, limit: int = 10) -> List[Transaction]:
        response = await self.client.get(f"{self.base_url}/api/explorer/transactions", params={"limit": limit})
        response.raise_for_status()
        return [Transaction(**t) for t in response.json()]
