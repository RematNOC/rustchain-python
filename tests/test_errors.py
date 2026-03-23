import pytest
import httpx
from rustchain import RustChainClient
from rustchain.exceptions import NodeUnreachableError, APIError

@pytest.mark.asyncio
async def test_node_unreachable(respx_mock):
    respx_mock.get("https://offline.node/health").mock(side_effect=httpx.ConnectError("Offline"))
    async with RustChainClient("https://offline.node") as client:
        with pytest.raises(NodeUnreachableError):
            await client.get_health()

@pytest.mark.asyncio
async def test_api_error_response(respx_mock):
    respx_mock.get("https://broken.node/epoch").mock(return_value=httpx.Response(500))
    async with RustChainClient("https://broken.node") as client:
        with pytest.raises(APIError):
            await client.get_epoch()

@pytest.mark.asyncio
async def test_balance_404_is_zero(respx_mock):
    # If wallet doesn't exist, should return 0 balance instead of failing
    respx_mock.get("https://node.test/api/balance/new_wallet").mock(return_value=httpx.Response(404))
    async with RustChainClient("https://node.test") as client:
        res = await client.get_balance("new_wallet")
        assert res.balance == 0.0
        assert res.wallet_id == "new_wallet"

@pytest.mark.asyncio
async def test_miner_optional_fields(respx_mock):
    # Test that it handles missing last_attest/first_attest correctly
    respx_mock.get("https://node.test/api/miners").mock(
        return_value=httpx.Response(200, json=[{
            "miner": "miner1", "hardware_type": "x86", "device_arch": "x86_64", 
            "device_family": "x86", "antiquity_multiplier": 1.0, "entropy_score": 0.5,
            "last_attest": None, "first_attest": None
        }])
    )
    async with RustChainClient("https://node.test") as client:
        miners = await client.get_miners()
        assert miners[0].last_attest is None

@pytest.mark.asyncio
async def test_explorer_transactions_mock(respx_mock):
    respx_mock.get("https://node.test/api/explorer/transactions").mock(
        return_value=httpx.Response(200, json=[{
            "id": "t1", "from": "w1", "to": "w2", "amount": 10.5,
            "signature": "s1", "status": "confirmed", "timestamp": 12345
        }])
    )
    async with RustChainClient("https://node.test") as client:
        txs = await client.explorer.get_recent_transactions()
        assert len(txs) == 1
        assert txs[0].from_wallet == "w1"
        assert txs[0].amount == 10.5
