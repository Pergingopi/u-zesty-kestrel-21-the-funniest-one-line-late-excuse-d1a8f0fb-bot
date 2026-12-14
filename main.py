#!/usr/bin/env python3
"""Entry for The Funniest One-Line Late Excuse.

Writes a single sentence (130 characters, inside the 160-character gate)
to entry.txt in the output folder: /output by default, or the folder named
by the first argument / OUTPUT_DIR for local runs. Standard library only.
"""

import os
import shutil
import sys
import tempfile

EXCUSE = (
    "Sorry I'm late \u2014 my neighbor's toddler waved at me from her "
    "stroller, and I was legally required to wave back until she got bored."
)
GATE_LIMIT = 160


def check_gate(text):
    """Return text unchanged when it passes the gate, else raise."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) > GATE_LIMIT:
        raise ValueError("entry exceeds the 160-character gate")
    return text


def encoded_excuse():
    """The exact bytes entry.txt carries: the sentence plus one newline."""
    return (check_gate(EXCUSE) + "\n").encode("utf-8")


def empty_folder(folder):
    """Remove everything inside folder, never the folder itself."""
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)


def write_entry(output_dir, payload):
    """Stage payload in a temp file inside output_dir, then rename it in.

    Staging inside the output folder keeps the rename on one filesystem
    (the grader mounts /output), and the mode is set to 0644 explicitly
    because mkstemp creates its file as 0600.
    """
    fd, staging = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(payload)
        os.chmod(staging, 0o644)
        os.replace(staging, os.path.join(output_dir, "entry.txt"))
    except BaseException:
        if os.path.exists(staging):
            os.unlink(staging)
        raise


def main(argv):
    output_dir = argv[1] if len(argv) > 1 else os.environ.get("OUTPUT_DIR", "/output")
    payload = encoded_excuse()
    os.makedirs(output_dir, exist_ok=True)
    empty_folder(output_dir)
    write_entry(output_dir, payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
