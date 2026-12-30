#!/usr/bin/env python3
"""Write the bus's one-sentence excuse to /output/entry.txt.

The excuse is spoken by the bus itself, in first person, in a single
sentence: it saw the rider and their shopping, it honestly wanted to
stop, but dispatch watches its little green dot crawl across their
screen, it was already four minutes late, and that dot has a
performance review on Friday.

The self-checks below enforce the contest gate before anything is
written: UTF-8 text of 1 to 280 characters, exactly one sentence,
and the bus speaking for itself rather than the rider narrating.
"""

import os
import re

MAX_CHARS = 280
SENTENCE_END = re.compile(r"[.!?]+(?=\s|$)")

EXCUSE = (
    "I did see you standing there with your shopping, and I honestly "
    "wanted to stop, but dispatch watches my little green dot crawl "
    "across their screen, I was already four minutes late, and that "
    "dot has a performance review on Friday."
)


def check_excuse(text: str) -> None:
    """Raise ValueError unless text is one bus-voiced sentence in gate."""
    if not text.strip():
        raise ValueError("excuse is blank")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} characters, gate is 1-{MAX_CHARS}")
    endings = SENTENCE_END.findall(text)
    if len(endings) != 1 or not text.endswith("."):
        raise ValueError(f"excuse must be exactly one sentence, found {len(endings)}")
    if not text.startswith("I "):
        raise ValueError("excuse must be spoken by the bus itself, in first person")
    for marker in ("dispatch", "green dot", "performance review"):
        if marker not in text:
            raise ValueError(f"excuse lost its specific detail: {marker!r}")


def build_entry() -> str:
    check_excuse(EXCUSE)
    return EXCUSE + "\n"


def main() -> None:
    text = build_entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(EXCUSE)} characters to {out_path}")


if __name__ == "__main__":
    main()
