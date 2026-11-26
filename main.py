#!/usr/bin/env python3
"""Write the one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only, deterministic, no network. The entry text is embedded
here so the program's output is byte-identical on every run.
"""

import os
import sys

# The excuse: the tests stay green because they never met the product.
# One clean line, no setup, no second sentence — exactly what the
# judge asked for: an agent's excuse, in the agent's own voice.
ENTRY = "All tests passed \u2014 I simply never told them the product exists."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # The grader reads entry.txt as a different user: make it
    # world-readable or the run fails (mode 0660 under umask 0007
    # caused run_completes rejections in an earlier sweep).
    os.chmod(path, 0o644)
    return 0

if __name__ == "__main__":
    sys.exit(main())
