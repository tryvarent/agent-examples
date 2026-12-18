"""Construct a read-only native Hermes command without model-generated evidence."""
import argparse
import re

CHAINS = {"robinhood", "ethereum", "base", "hyperevm"}

def command(tx_hash, chain="robinhood"):
    if not re.fullmatch(r"0x[0-9a-fA-F]{64}", tx_hash):
        raise ValueError("Expected a 32-byte transaction hash")
    if chain not in CHAINS:
        raise ValueError("Unsupported chain")
    return f"/txevidence {tx_hash.lower()} {chain}"

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("tx_hash")
    p.add_argument("--chain", default="robinhood", choices=sorted(CHAINS))
    a = p.parse_args()
    print(command(a.tx_hash, a.chain))

if __name__ == "__main__":
    main()
