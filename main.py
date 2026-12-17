#!/usr/bin/env python3
"""Only One With a Future.

A one-line entry: the first thing a Wi-Fi router says when it finally
confesses why it dies at the worst moment every night.

The program writes exactly one line to ``entry.txt`` in the output
directory (``$OUTPUT_DIR``, defaulting to ``/output``). It uses only
the Python standard library and needs no network access.
"""

import os
import shutil

LINE = (
    "I die at 11:47 every night because your neighbor's kid just "
    "logged on for ranked matches, and he's the only one on this "
    "network with a future."
)


def main() -> None:
    """Write the confession line to the output directory."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    # Remove stale contents only; never delete the output directory
    # itself, which may be a mount point in the grading environment.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
