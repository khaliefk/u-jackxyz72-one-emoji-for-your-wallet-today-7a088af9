"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt (fallback: ./entry.txt).
"""

from pathlib import Path

# Melting face: the wallet is in meltdown. Liquidated, sliding down the
# chart, still smiling through it. One codepoint (U+1FAE0), no ZWJ or
# variation selector, so "exactly one emoji" holds byte for byte.
ENTRY = "🫠"


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert len(ENTRY) == 1, "entry must be exactly one emoji (one codepoint)"
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY, "no stray whitespace"

    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        out = Path("entry.txt")
        out.write_text(ENTRY, encoding="utf-8")

    # Read back and confirm the file holds the emoji and nothing else:
    # no trailing newline, no second character, no encoding drift.
    written = out.read_text(encoding="utf-8")
    assert written == ENTRY, f"readback mismatch: {written!r} != {ENTRY!r}"

    print(f"{ENTRY} (U+{ord(ENTRY):04X}, {len(ENTRY)} chars) -> {out}")


if __name__ == "__main__":
    main()
