"""Mademoiselle at the Kitchen Table - copycat perfume recipe entry."""

import os

ENTRY_TEXT = """Mademoiselle at the Kitchen Table (10 ml spray)
You need: 10 ml glass spray bottle, dropper, funnel, perfumer's alcohol or 95% vodka.
1. Base first: 4 drops white musk fragrance oil, 3 patchouli, 2 vetiver, 2 vanilla extract.
2. Heart: 4 drops May rose, 3 jasmine, 3 lychee fragrance oil.
3. Top: 14 drops Sicilian orange, 8 bergapten-free bergamot.
4. Twist: 1 drop pink peppercorn oil, the sparkle of a freshly peeled orange.
5. Top up to 10 ml with alcohol, cap, shake 30 seconds, rest 1 hour (no long maceration), shake again.
Patch-test your inner elbow first; spray wrists and neck, not your face. Bright citrus first, rose-lychee heart, clean musky dry-down."""


def validate_entry(text):
    """Check the entry fits the 1-800 character bounty limit."""
    if not 1 <= len(text) <= 800:
        raise ValueError("entry text must be 1-800 characters")
    return text


def write_entry():
    """Write the entry text to /output/entry.txt, falling back locally."""
    validate_entry(ENTRY_TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY_TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY_TEXT)
    return target


if __name__ == "__main__":
    path = write_entry()
    print(path)
    print(len(ENTRY_TEXT))
