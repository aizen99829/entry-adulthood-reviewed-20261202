#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

A tiny make.fun program entry: it prints exactly one sentence -- a
product-style review of being an adult -- to standard output, and then
best-effort writes that same sentence to the output file.

The program is fully deterministic (the same sentence on every run),
uses only the Python standard library, and always exits 0. The
sentence stays inside the 25-word limit of the competition.
"""

import os
import sys

# The review itself: one sentence, funny, painfully honest, and true
# for almost everyone who has ever paid a bill.
SENTENCE = (
    "Adulthood is a subscription you never signed up for: the free trial "
    "was childhood, the premium plan is bills, and customer support never "
    "answers."
)


def output_path():
    """Return the path of the output file for this entry.

    The grader sets MAKEFUN_OUTPUT_DIR; without it we fall back to
    the conventional /output directory. The file is always entry.txt.
    """
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def save_sentence_quietly(sentence):
    """Best-effort write of the sentence; never raise, never print.

    Any failure (missing directory, read-only location, anything else)
    is swallowed silently so the program still exits 0 -- the stdout
    line is the entry, the file is only a convenience copy.
    """
    try:
        with open(output_path(), "w", encoding="utf-8") as handle:
            handle.write(sentence + "\n")
    except Exception:
        pass


def main():
    """Print the sentence first, then save a copy, then exit 0.

    Printing comes first on purpose: nothing is allowed to write a
    file to the working directory (or anywhere else) before the one
    line has reached stdout.
    """
    print(SENTENCE, flush=True)
    save_sentence_quietly(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
