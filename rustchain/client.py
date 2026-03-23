import httpx
from .models import HealthResponse, EpochResponse, MinerResponse, BalanceResponse, AttestationResponse
from .exceptions import RustChainError, NodeUnreachableError, APIError
from .explorer.client import ExplorerClient
from typing import List, Optional

class RustChainClient:
    def __init__(self, base_url: str, timeout: float = 30.0, verify_ssl: bool = False):
        self.base_url = base_url.rstrip('/')
        self.client = httpx.AsyncClient(timeout=timeout, verify=verify_ssl)
        self.explorer = ExplorerClient(self.base_url, self.client)

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.close()

    async def close(self):
        await self.client.aclose()

    async def get_health(self) -> HealthResponse:
        try:
            response = await self.client.get(f"{self.base_url}/health")
            response.raise_for_status()
            return HealthResponse(**response.json())
        except httpx.HTTPError as e:
            raise NodeUnreachableError(f"Failed to reach node at {self.base_url}") from e

    async def get_epoch(self) -> EpochResponse:
        try:
            response = await self.client.get(f"{self.base_url}/epoch")
            response.raise_for_status()
            return EpochResponse(**response.json())
        except httpx.HTTPError as e:
            raise APIError("Failed to fetch current epoch") from e

    async def get_miners(self) -> List[MinerResponse]:
        try:
            response = await self.client.get(f"{self.base_url}/api/miners")
            response.raise_for_status()
            return [MinerResponse(**m) for m in response.json()]
        except httpx.HTTPError as e:
            raise APIError("Failed to fetch miner list") from e

    async def get_balance(self, wallet_id: str) -> BalanceResponse:
        try:
            response = await self.client.get(f"{self.base_url}/api/balance/{wallet_id}")
            response.raise_for_status()
            return BalanceResponse(wallet_id=wallet_id, **response.json())
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                return BalanceResponse(wallet_id=wallet_id, balance=0.0)
            raise APIError(f"Failed to fetch balance for {wallet_id}") from e
        except httpx.HTTPError as e:
            raise NodeUnreachableError("Node is currently unreachable") from e

    async def transfer(self, from_wallet: str, to_wallet: str, amount: float, signature: str) -> dict:
        payload = {
            "from": from_wallet,
            "to": to_wallet,
            "amount": amount,
            "signature": signature
        }
        try:
            response = await self.client.post(f"{self.base_url}/api/transfer", json=payload)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPError as e:
            raise APIError(f"Transfer failed: {str(e)}") from e

    async def get_attestation_status(self, miner_id: str) -> AttestationResponse:
        try:
            response = await self.client.get(f"{self.base_url}/api/attestation/{miner_id}")
            response.raise_for_status()
            return AttestationResponse(miner_id=miner_id, **response.json())
        except httpx.HTTPError as e:
            raise APIError(f"Failed to fetch attestation for {miner_id}") from e
