#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner — v2.

Writes exactly one line to entry.txt: no trailing newline, no second
line, no explainer. Before writing, the program proves the line
would pass the competition gate (UTF-8, 1 to 200 characters, not
only whitespace) and fails loudly instead of shipping a line that
would be refused.

Why v2 leaves v1 behind: v1 ("the phone scammer hung up on ME ...
halfway through 1978") fell from 1069/4320 to 3668/5891 — the
scammer premise is the field's most crowded grandpa premise, so
the reversal is understood before it lands. v2 is a different
family-chat situation entirely: a polite request, the exact
compliment grandpa proudly sent, and one concrete absurd image as
the last content beat. The joke is his warmth and his small
confusion, confessed in the sign-off.
"""

import os
import sys

MAX_CHARS = 200

# Beats, revised on read-aloud (second pass): the first draft
# ("Please put names on the baby photos, I just congratulated a
# baked potato on having your mother's eyes") blurred whose baby
# it was and spent the potato mid-sentence. The revision quotes
# the compliment he actually sent — voice, not narration — and
# holds "baked potato" to the end, where the laugh is. "Baked"
# stays: it makes the potato unmistakably a potato, not a nickname
# for the baby. The sign-off stays: it is the confession.
REQUEST = "Update: please label the baby photos."
MISTAKE = 'I just sent "He has your eyes" to a baked potato.'
SIGN_OFF = "Love, Grandpa."


def build_line():
    """Join the three beats into the single entry line."""
    return " ".join([REQUEST, MISTAKE, SIGN_OFF])


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the gate or the brief, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    # The brief, checked mechanically where it can be: a grandpa text
    # confessing his own mistake, not a joke about a grandpa.
    if not text.startswith("Update: please label the baby photos."):
        failures.append("entry must open as grandpa's family-chat request")
    if '"He has your eyes"' not in text:
        failures.append("the quoted compliment is the voice; it must stay")
    # The potato is the punchline, so guard it explicitly — a future
    # edit that softens it to "the wrong photo" would keep the gate
    # green and kill the joke.
    if "to a baked potato." not in text:
        failures.append("the baked-potato beat must survive: it is the punchline")
    if not text.endswith(SIGN_OFF):
        failures.append("entry must close with grandpa's sign-off")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    line = build_line()
    failures = gate_failures(line)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
