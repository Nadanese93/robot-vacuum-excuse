"""The Robot Vacuum's Funniest Excuse — Make.fun entry.

Writes one line (at most 120 characters) to entry.txt in the output
directory the harness provides: MAKEFUN_OUTPUT_DIR, or the first
command-line argument, or /output by default. Deterministic and
idempotent: the same bytes every run, no trailing newline.
"""

import os
import sys
from pathlib import Path

ENTRY = "My cliff sensor saw the rug's edge and panicked. I am not falling down the stairs for one crumb."


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path("/output")


def main() -> int:
    expected = ENTRY.encode("utf-8")
    if b"\n" in expected or b"\r" in expected:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_bytes(expected)
    # Round-trip verification: read the file back and reject if the
    # bytes on disk differ from the entry, or if a newline slipped in.
    written = target.read_bytes()
    if written != expected or b"\n" in written or b"\r" in written:
        print("error: round-trip verification failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
