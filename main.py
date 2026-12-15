"""Technically True: a one-line late excuse that can literally be true.

The joke is not an invented disaster. A wedding party really can block
a staircase while posing, and anyone caught behind them really can end
up standing in the background of the photos. That makes the excuse
sayable with a straight face: every clause is plain, checkable, and
ordinary, yet the final word flips the speaker from delayed bystander
to unwilling extra. The entry therefore stays a single line, well
under the 180-character limit, with no extra explanation attached.
"""

import os

# The whole submission: one line, kept exactly as written.
ENTRY = "A wedding party blocked the stairs for photos, so now I'm in the photos."

MAX_ENTRY_CHARS = 180


def write_entry(output_dir):
    """Write ENTRY as a single newline-terminated line in output_dir."""
    # Guard the format the contest expects before touching the disk:
    # exactly one line, and no longer than the stated limit.
    if "\n" in ENTRY or len(ENTRY) > MAX_ENTRY_CHARS:
        raise ValueError("entry must be one line within the character limit")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return path


def main():
    # The runner points MAKEFUN_OUTPUT_DIR at its collection folder;
    # /output is the documented fallback when it is not set.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(output_dir)


if __name__ == "__main__":
    main()
