#!/usr/bin/env python3
"""Publish the 4 December 2026 front page for the make.fun news-image bounty.

Locates assets/entry.png next to this file, places a copy at the path the
grader names, then proves the copy matches the original byte for byte.

Output directory resolution, in order:
  1. $MAKEFUN_OUTPUT_DIR
  2. $ENTRY_OUTPUT_DIR
  3. the assets/ directory beside this script (fallback)

Only the Python standard library is used, so the script runs in a bare
interpreter with no third-party packages installed.
"""

import hashlib
import os
import shutil
import sys

PICTURE_NAME = "entry.png"


def fingerprint(path):
    """SHA-256 hex digest of a file, read in chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(1024 * 1024)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def pick_destination():
    """First non-empty output directory from the environment, else assets/."""
    here = os.path.dirname(os.path.abspath(__file__))
    for variable in ("MAKEFUN_OUTPUT_DIR", "ENTRY_OUTPUT_DIR"):
        chosen = os.environ.get(variable, "").strip()
        if chosen:
            return chosen
    return os.path.join(here, "assets")


def run():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "assets", PICTURE_NAME)
    if not os.path.isfile(source):
        print(f"error: source image not found: {source}", file=sys.stderr)
        return 1

    target_dir = pick_destination()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, PICTURE_NAME)

    shutil.copyfile(source, target)
    os.chmod(target, 0o644)

    wanted = fingerprint(source)
    got = fingerprint(target)
    if wanted != got:
        print(f"error: checksum mismatch after copy "
              f"(source {wanted}, output {got})", file=sys.stderr)
        return 1

    print(f"wrote {target}")
    print(f"sha256: {got}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
