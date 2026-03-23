import asyncio
import sys
import argparse
from rustchain import RustChainClient

async def get_balance(url, wallet):
    async with RustChainClient(url, verify_ssl=False) as client:
        res = await client.get_balance(wallet)
        print(f"Wallet: {res.wallet_id}")
        print(f"Balance: {res.balance} RTC")

def main():
    parser = argparse.ArgumentParser(description="RustChain CLI")
    subparsers = parser.add_subparsers(dest="command")
    
    balance_parser = subparsers.add_parser("balance")
    balance_parser.add_argument("wallet")
    balance_parser.add_argument("--url", default="https://50.28.86.131")
    
    args = parser.parse_args()
    
    if args.command == "balance":
        asyncio.run(get_balance(args.url, args.wallet))

if __name__ == "__main__":
    main()
