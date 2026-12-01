#!/usr/bin/env python3
"""Account 1 entry builder: "The Funniest Thing Your Washing Machine Would Say".

Unlike a single frozen string, the line is assembled here from four
named clauses plus fixed separators, then checked twice (length, then
SHA-256) before anything is written. The checks exist so a typo in a
fragment fails loudly instead of silently changing the scored bytes.

Contract (must not change):
- entry.txt holds exactly the 124-character line, no trailing newline.
- Output directory comes from MAKEFUN_OUTPUT_DIR, else "/output".
- Pure standard library only.
- The file is written directly with open() and chmod 0644; never
  through a temporary file plus rename.
"""

import hashlib
import os

# --- Clauses of the joke ---------------------------------------------------
# Beat 1: the confession. Beat 2: the buffet. Beat 3: the ride.
# Beat 4: the shrug at the shocked owner.
CONFESSION = "I ate one sock and I'm not even sorry"
STUFFED = "you stuff me like a buffet"
SPUN = "spin me like a ride"
SHRUG = "then act shocked when one vanishes."

# --- Fixed separators ------------------------------------------------------
EM_DASH_GAP = " — "  # em dash with a space on each side
CLAUSE_GAP = ", "

EXPECTED_LEN = 124
EXPECTED_SHA256 = (
    "e22624798edc1f4bb20c019e83530062f74b1c91b032ef0766de11c6e9d9ab78"
)


def _tidy(fragment):
    """Collapse any stray whitespace inside one fragment.

    The fragments below are already clean, so this is a no-op for them;
    it only guards against an accidental double space or newline
    creeping into a fragment during a future edit.
    """
    return " ".join(fragment.split())


def _check_length(line):
    """Reject the line unless it is exactly the expected length."""
    if len(line) != EXPECTED_LEN:
        raise ValueError(
            "entry length is %d, expected %d" % (len(line), EXPECTED_LEN)
        )
    return line


def _check_digest(line):
    """Reject the line unless its SHA-256 matches the frozen entry."""
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("entry digest mismatch: got %s" % digest)
    return line


def assemble_line():
    """Join the four clauses into the single entry line.

    The confession is separated from the rest by the em-dash gap; the
    remaining three clauses are comma-joined. Both checks run here so
    the returned string is proven byte-identical to the frozen entry.
    """
    clauses = [_tidy(CONFESSION), _tidy(STUFFED), _tidy(SPUN), _tidy(SHRUG)]
    head = clauses[0]
    body = CLAUSE_GAP.join(clauses[1:])
    line = EM_DASH_GAP.join([head, body])
    return _check_digest(_check_length(line))


def resolve_output_dir():
    """Grader-provided output dir, falling back to /output locally."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry():
    """Write the validated line straight to entry.txt, no temp file."""
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(assemble_line())
    os.chmod(target, 0o644)
    return target


def main():
    write_entry()


if __name__ == "__main__":
    main()
