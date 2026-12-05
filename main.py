"""One Line, 2027: The Bold Bitcoin and AI Call.

make.fun bounty entry: a single bold prediction line for 2027,
written to /output/entry.txt (gate: 1-180 characters).
"""

LINE = "By December 2027 Bitcoin tops $250,000 as AI agents settle micropayments on-chain, and the first AI-run fund outperforms every human hedge fund."

OUTPUT_PATH = "/output/entry.txt"


def main():
    import os

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
