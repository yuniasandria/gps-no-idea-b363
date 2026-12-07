#!/usr/bin/env python3
"""GPS one-liner entry for make.fun: The GPS Has No Idea Where You Are.

Writes exactly one joke line, spoken by a GPS unit to a driver who is
completely lost, to entry.txt. Pure standard library, deterministic,
no network, no subprocesses.

Batch 363 (v2): the line keeps the v1 (batch 343r2) structure — missed the
same exit three times, so the exit gets promoted to the destination, and
the GPS declares arrival — with the weak point fixed: the flat closer is
replaced by a cheerful five-star request, the machine asking the lost
driver to rate a trip that went nowhere.
"""

import os

LINE = (
    "You have missed the same exit three times, so I have promoted it to "
    "your destination. Congratulations, we are here. Five stars, please."
)


def write_entry(path):
    """Write the single joke line to path, creating parent dirs as needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    primary = os.path.join(output_dir, "entry.txt")
    write_entry(primary)
    fallback = os.path.join("/output", "entry.txt")
    if os.path.abspath(fallback) != os.path.abspath(primary):
        # Best-effort second copy: the primary write above is the entry.
        # A fallback failure (e.g. /output not writable in some sandbox)
        # must never turn an already-written entry into a failed run.
        try:
            write_entry(fallback)
        except OSError:
            pass


if __name__ == "__main__":
    main()
