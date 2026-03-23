import asyncio
import sys
from rustchain import RustChainClient

async def test_node_connection():
    # Use the live test node from the bounty
    async with RustChainClient("https://50.28.86.131", verify_ssl=False) as client:
        print("Testing RustChainClient...")
        try:
            health = await client.get_health()
            print(f"Health check: OK (Version: {health.version})")
            
            epoch = await client.get_epoch()
            print(f"Current Epoch: {epoch.epoch} (Slot: {epoch.slot})")
            
            miners = await client.get_miners()
            print(f"Active Miners: {len(miners)}")
            if miners:
                print(f"Sample Miner: {miners[0].miner} (Arch: {miners[0].device_arch})")
            
            print("SDK Test SUCCESSFUL")
        except Exception as e:
            print(f"SDK Test FAILED: {str(e)}")
            sys.exit(1)

if __name__ == "__main__":
    asyncio.run(test_node_connection())
