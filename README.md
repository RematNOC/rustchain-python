# RustChain Python SDK

Async Python SDK for interacting with RustChain nodes.

## Installation

```bash
pip install rustchain
```

## Quickstart

```python
import asyncio
from rustchain import RustChainClient

async def main():
    async with RustChainClient("https://50.28.86.131") as client:
        health = await client.get_health()
        print(f"Node health: {health.ok}")

        epoch = await client.get_epoch()
        print(f"Current epoch: {epoch.epoch}")

if __name__ == "__main__":
    asyncio.run(main())
```
