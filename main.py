#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — entry generator.

Writes one single-sentence cooking upgrade (<= 180 characters) to
/output/entry.txt. Pure Python stdlib, fully deterministic.
"""

import hashlib
import os

SENTENCE = (
    "Whisk a knob of cold butter and a spoonful of white miso into the "
    "broth off the heat until it turns glossy, nutty and silken, coating "
    "every noodle like a ramen-bar bowl."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    sentence = SENTENCE.strip()
    # Gate: one sentence, 1-180 characters, and not only whitespace.
    # The file holds the sentence byte-for-byte, no trailing newline.
    assert sentence, "sentence must not be empty"
    assert 1 <= len(sentence) <= 180, f"length {len(sentence)} out of range"
    assert sentence.endswith("."), "must end with a period"
    assert sentence.count(".") == 1, "must be exactly one sentence"

    # Write the sentence exactly, with no trailing newline, so the
    # file is byte-identical to the 169-character sentence itself.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(sentence)

    digest = hashlib.sha256(sentence.encode("utf-8")).hexdigest()
    print(f"Wrote {len(sentence)} characters to {OUTPUT_PATH}")
    print(f"sha256: {digest}")


if __name__ == "__main__":
    main()
