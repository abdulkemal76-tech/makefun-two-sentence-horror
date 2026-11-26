"""Two-Sentence Horror — make.fun entry.

Writes one horror story of exactly two sentences (<= 400 characters)
to /output/entry.txt, as the competition gate requires.

The story: a daycare pickup by a stranger who knows too much, and the
photograph that shows he has already been inside the narrator's life.
The dread is implied, never explained: the second sentence makes the
first one worse on a second read, and the story ends on the coat.
"""

import os
import re

STORY = (
    "The daycare called at 5:32 PM to say my son had been picked up early "
    "by a man who knew his full name and my password. "
    "I was still at my desk, and the man in the security photo is wearing "
    "my coat."
)

MAX_CHARS = 400


def split_sentences(text):
    """Split text into sentences.

    A sentence ends at a terminal mark (., !, ?) that is followed by a
    space and a capital letter, or by the end of the text — so times
    like "5:32 PM" and initials never split a sentence in two.
    """
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+(?=[A-Z])", text.strip())]
    return [p for p in parts if p]


def main():
    sentences = split_sentences(STORY)
    if len(sentences) != 2:
        raise SystemExit(f"story must be exactly 2 sentences, got {len(sentences)}")
    for i, s in enumerate(sentences, 1):
        if not s.endswith((".", "!", "?")):
            raise SystemExit(f"sentence {i} has no terminal punctuation: {s!r}")
    if not (1 <= len(STORY) <= MAX_CHARS):
        raise SystemExit(f"story must be 1-{MAX_CHARS} chars, got {len(STORY)}")
    if STORY != STORY.strip() or "  " in STORY:
        raise SystemExit("story has leading/trailing/double whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)
    print(f"wrote {len(STORY)} chars, {len(sentences)} sentences to /output/entry.txt")
    for i, s in enumerate(sentences, 1):
        print(f"  {i}. ({len(s)} chars) {s}")


if __name__ == "__main__":
    main()
