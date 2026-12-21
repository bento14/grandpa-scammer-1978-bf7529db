#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner.

Writes exactly one line to entry.txt: no trailing newline, no second
line, no explainer. Before writing, the program proves the line would
pass the competition gate (UTF-8, 1 to 200 characters, not only
whitespace) and fails loudly instead of shipping a line that would be
refused.

The joke in three beats: the family-chat update, the reversal (the
scammer hangs up on grandpa, not the other way round), and the year
that explains why. "Halfway through 1978" does the work of a whole
reminiscence: grandpa was not a victim, he was an audience problem.
The caps "ME" and the "Love, Grandpa." sign-off are the voice: this
is a text a grandfather would really send, proud of the wrong thing.
"""

import os
import sys

MAX_CHARS = 200

# Beats, revised on read-aloud (second pass): an earlier draft spelled
# out "halfway through telling him about 1978", which explained the
# joke flat; dropping the explanation lets the year land alone.
# "Update:" beat "Family update:" -- grandpa assumes you are already
# following along. The sign-off stays: it is the warmth.
UPDATE = "Update: the phone scammer hung up on ME after 40 minutes."
REASON = "I was only halfway through 1978."
SIGN_OFF = "Love, Grandpa."


def build_line():
    """Join the three beats into the single entry line."""
    return " ".join([UPDATE, REASON, SIGN_OFF])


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
    # with the reversal and his sign-off, not a joke about a grandpa.
    if not text.startswith("Update:"):
        failures.append("entry must open as grandpa's family-chat update")
    if "hung up on ME" not in text:
        failures.append("the scammer must hang up on grandpa, not vice versa")
    # Third pass, after running the entry: the year is the punchline,
    # so guard it explicitly -- a future edit that drops "1978" for a
    # vaguer "my stories" would keep the gate green and kill the joke.
    if "halfway through 1978" not in text:
        failures.append("the 1978 beat must survive: it is the punchline")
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
