#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — funniest one-line 1-star review.

Writes the final entry to /output/entry.txt and verifies it against the
bounty gate: UTF-8 text, 1-159 characters, a single line.
Standard library only; no network calls.
"""

import os

ENTRY = "Listed as 'habitable.' Rent: eight hours of sleep a night, no exceptions."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "output"
)
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check(entry: str) -> None:
    """Assert the entry satisfies every gate rule."""
    assert isinstance(entry, str), "entry must be a string"
    assert 1 <= len(entry) <= 159, f"length {len(entry)} outside 1-159"
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert "  " not in entry, "entry must not contain double spaces"
    assert entry == entry.strip(), "entry must not have leading/trailing whitespace"
    lowered = entry.lower()
    assert "habitable" in lowered, "entry must frame the planet as a listed product"
    assert "sleep" in lowered, "entry must carry the sleep-rent complaint"


def main() -> None:
    check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    check(written)
    assert written == ENTRY, "round-trip mismatch"
    print(written)
    print(f"characters: {len(written)}")


if __name__ == "__main__":
    main()
