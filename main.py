"""One-line entry for the make.fun bounty "One Line Only: Your Cat's Honest Review of You".
Writes a single line to /output/entry.txt. Deterministic: fixed text, no randomness, no network, no time.
"""
import os
ENTRY = "He feeds me on time, but his 3 a.m. keyboard solos remain under review."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
