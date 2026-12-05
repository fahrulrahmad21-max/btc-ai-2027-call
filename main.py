"""One Line, 2027: The Bold Bitcoin and AI Call.

make.fun bounty entry: a single bold prediction line for 2027,
written to /output/entry.txt (gate: 1-180 characters).
"""

# The entry text, rebuilt from its named parts so every claim stays
# visible and editable on its own.
WHEN = "By December 2027"
BITCOIN_CALL = "Bitcoin tops $250,000"
AI_PAYMENTS = "as AI agents settle micropayments on-chain"
FUND_CALL = "and the first AI-run fund outperforms every human hedge fund."

TEXT = f"{WHEN} {BITCOIN_CALL} {AI_PAYMENTS}, {FUND_CALL}"

# Gate: the entry must be a single line of 1-180 characters.
assert 1 <= len(TEXT) <= 180, f"entry length {len(TEXT)} outside 1-180 chars"

OUTPUT_PATH = "/output/entry.txt"


def main():
    import os

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
