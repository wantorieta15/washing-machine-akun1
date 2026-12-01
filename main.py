"""The Funniest Thing Your Washing Machine Would Say - make.fun entry (Account 1).

Bounty: "The Funniest Thing Your Washing Machine Would Say" - one short
first-person line in the washing machine's voice. The gate allows 1 to 280
characters; this entry is 124 characters.

Why this line works
-------------------
The machine is smug and unapologetic from the first word ("I ate one sock
and I'm not even sorry"), and the joke stays inside the machine's own
world: it is stuffed like a buffet, spun like a ride, and then blamed when
a sock vanishes. The laugh lands on the turn from the owner's complaint to
the machine's shrug - the sock thief is not an accident, it is the machine
talking back. The voice (smug, theatrical, unbothered) holds from the
first word to the last, and every image - buffet, carnival ride, shocked
owner - comes out of the drum and the spin cycle, not any other room
in the house.

Output contract (do not change)
--------------------------------
- entry.txt contains exactly one line: the ENTRY string below.
- No trailing newline: the grader counts every character, so a trailing
  newline would add a character and change the score.
- Length: 124 characters, inside the 1-280 gate and the ~95-125 target.
- Pure Python standard library only; no third-party dependencies.
- The file is written directly (open + chmod 0644), never via a
  temporary file plus rename, so the graded file stays readable.
"""

import os

# The entry, frozen. One line, 124 characters, no trailing newline.
# Do not edit this string: the score depends on these exact bytes.
ENTRY = "I ate one sock and I'm not even sorry — you stuff me like a buffet, spin me like a ride, then act shocked when one vanishes."


def build_entry():
    """Return the entry line exactly as it must be written.

    The helper exists so main() - and any future caller - gets the
    entry from a single place instead of inlining the literal.
    It returns ENTRY unchanged: no stripping, no newline, no
    reformatting of any kind.
    """
    return ENTRY


def main():
    # The grader sets MAKEFUN_OUTPUT_DIR; fall back to /output so
    # the script also works when run locally by hand.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write directly to the final path (never atomic-write via a
    # temp file + rename: that leaves mode 0600 and the grader
    # cannot read it). No trailing newline: the gate counts
    # every character in the file.
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
