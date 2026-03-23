import pytest
import httpx
from rustchain import RustChainClient

@pytest.mark.asyncio
async def test_health_mock(respx_mock):
    respx_mock.get("https://node.test/health").mock(
        return_value=httpx.Response(200, json={"ok": True, "version": "1.0.0", "uptime_s": 100, "db_rw": True, "tip_age_slots": 0, "backup_age_hours": 0.5})
    )
    async with RustChainClient("https://node.test") as client:
        health = await client.get_health()
        assert health.ok is True
        assert health.version == "1.0.0"

@pytest.mark.asyncio
async def test_epoch_mock(respx_mock):
    respx_mock.get("https://node.test/epoch").mock(
        return_value=httpx.Response(200, json={"epoch": 100, "slot": 1000, "blocks_per_epoch": 144, "enrolled_miners": 5, "epoch_pot": 10.0, "total_supply_rtc": 1000000})
    )
    async with RustChainClient("https://node.test") as client:
        epoch = await client.get_epoch()
        assert epoch.epoch == 100
        assert epoch.enrolled_miners == 5

@pytest.mark.asyncio
async def test_miners_mock(respx_mock):
    respx_mock.get("https://node.test/api/miners").mock(
        return_value=httpx.Response(200, json=[{
            "miner": "miner1", "hardware_type": "x86", "device_arch": "x86_64", 
            "device_family": "x86", "antiquity_multiplier": 1.0, "entropy_score": 0.5
        }])
    )
    async with RustChainClient("https://node.test") as client:
        miners = await client.get_miners()
        assert len(miners) == 1
        assert miners[0].miner == "miner1"

@pytest.mark.asyncio
async def test_balance_mock(respx_mock):
    respx_mock.get("https://node.test/api/balance/wallet1").mock(
        return_value=httpx.Response(200, json={"balance": 500.0, "staked": 100.0})
    )
    async with RustChainClient("https://node.test") as client:
        balance = await client.get_balance("wallet1")
        assert balance.balance == 500.0
        assert balance.wallet_id == "wallet1"

@pytest.mark.asyncio
async def test_explorer_blocks_mock(respx_mock):
    respx_mock.get("https://node.test/api/explorer/blocks").mock(
        return_value=httpx.Response(200, json=[{
            "id": "b1", "epoch": 1, "slot": 1, "miner": "m1", "transactions": 0,
            "hash": "h1", "parent_hash": "p1", "timestamp": 12345
        }])
    )
    async with RustChainClient("https://node.test") as client:
        blocks = await client.explorer.get_recent_blocks()
        assert len(blocks) == 1
        assert blocks[0].id == "b1"

@pytest.mark.asyncio
async def test_transfer_mock(respx_mock):
    respx_mock.post("https://node.test/api/transfer").mock(
        return_value=httpx.Response(200, json={"status": "success", "txid": "t1"})
    )
    async with RustChainClient("https://node.test") as client:
        res = await client.transfer("w1", "w2", 10.0, "sig1")
        assert res["status"] == "success"

@pytest.mark.asyncio
async def test_attestation_status_mock(respx_mock):
    respx_mock.get("https://node.test/api/attestation/m1").mock(
        return_value=httpx.Response(200, json={"is_active": True, "last_attestation_slot": 123, "reputation": 0.95})
    )
    async with RustChainClient("https://node.test") as client:
        res = await client.get_attestation_status("m1")
        assert res.is_active is True
        assert res.reputation == 0.95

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
