"""Cat sat on your shoes: the one-line late excuse.

Writes the excuse to /output/entry.txt, under 160 characters.
The cat is cast as a landlord collecting rent, which makes
moving him feel like starting a war rather than getting dressed.
Revised: "declaration of war" kept as the closing beat.
"""
import os

ENTRY = (
    "Sorry I'm late — my cat is sitting on my shoes with the "
    "calm of a landlord collecting rent, and moving him would "
    "be a declaration of war."
)


def main() -> None:
    if not 1 <= len(ENTRY) < 160:
        raise ValueError("entry must be under 160 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
