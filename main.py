#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Writes one Yelp-style review line, from the noodle packet's point
of view, to /output/entry.txt (or $OUTPUT_DIR/entry.txt when set).
"""

import os

# The spinach is the witness: Sunday's grocery run was the resolution,
# Tuesday 2:11am is the relapse, and the packet knew all along.
REVIEW = (
    "★★☆☆☆ He bought spinach Sunday like a new man; Tuesday "
    "2:11am, I'm his third packet this week, back in the unwashed "
    "mug — the spinach and I both knew."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires 1-199 characters,
    # not only whitespace. Fail loudly rather than ship invalid text.
    assert 1 <= len(REVIEW) <= 199, f"review is {len(REVIEW)} chars"
    assert REVIEW.strip(), "review must not be only whitespace"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
