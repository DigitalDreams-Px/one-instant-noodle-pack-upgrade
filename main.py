"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text sentence — one real-world upgrade that turns
a packet of instant noodles into a restaurant-grade bowl — to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Pure Python standard library; deterministic output.
"""

import os

ENTRY = (
    "Crack an egg into the simmering broth and swirl it into silky "
    "golden ribbons \u2014 suddenly your 50-cent noodles taste like "
    "a $15 bowl from a ramen bar."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
