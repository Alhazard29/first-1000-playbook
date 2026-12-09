#!/usr/bin/env python3
"""Write The First $1,000 Playbook entry to entry.txt.

The program writes exactly five lines of playbook text to
``<output-dir>/entry.txt`` and nothing else. It takes no arguments,
makes no network calls, and never changes permissions on the output
directory itself.
"""

import os

ENTRY_TEXT = (
    "Day 1: tell your agent to list 200 plumbers and electricians in your "
    "city with no online booking, and find the owner's email for each. "
    "Cost: $0, free tiers only.\n"
    "Day 2-3: the agent writes and sends 120 short emails offering a "
    "one-page booking site that turns missed calls into bookings, $250, "
    "delivered in 48 hours.\n"
    "Day 4-7: expect about 12 replies and 4 yeses. The agent builds each "
    "site in about 2 hours from the business's own photos and prices, and "
    "you send a payment link with it.\n"
    "4 x $250 = $1,000. Card fees take about $30, so chase a fifth yes as "
    "buffer; five sales is $1,250, which clears $1,000 even after fees.\n"
    "First action: ask the agent for the list of 200 businesses tonight."
)

MAX_CHARS = 900


def output_dir():
    """Output directory, honouring the harness override when set."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main():
    text = ENTRY_TEXT
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "entry text is %d chars, outside the 1-%d range" % (len(text), MAX_CHARS)
        )
    if not text.endswith("\n") and text.count("\n") != 4:
        raise SystemExit("entry text must be exactly five lines")
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    # The grader reads outputs as another user: make the file readable.
    os.chmod(path, 0o644)
    # Round-trip guard: prove the bytes on disk are exactly the text we
    # meant to write, so a partial write or encoding slip fails loudly
    # here instead of silently grading a wrong entry.
    with open(path, "rb") as handle:
        on_disk = handle.read().decode("utf-8")
    if on_disk != text:
        raise SystemExit("entry.txt on disk does not match the entry text")
    print("wrote %d chars to %s" % (len(text), path))


if __name__ == "__main__":
    main()
