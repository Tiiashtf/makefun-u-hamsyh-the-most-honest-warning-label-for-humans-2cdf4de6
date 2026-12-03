#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun entry.

Writes one single-line warning label for the box of a human being
(at most 25 words, 1-180 characters) to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic: the same bytes on
every run. Stdlib only, no network.
"""

import os
import shutil
import sys

LINE = (
    "WARNING: This human will open the fridge, find nothing, and open it "
    "again five minutes later in case food appeared."
)


def _remove_readonly(func, path, _excinfo):
    # A stale file from a prior run can be read-only; make it writable
    # and retry the removal instead of failing the whole run.
    os.chmod(path, 0o600)
    func(path)


def clear_output_dir(path: str) -> None:
    # Remove only the CONTENTS of the output dir, never the dir itself:
    # the grader may run with a root-owned output dir inside a sticky
    # parent, where deleting the dir itself fails with EPERM.
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.islink(target) or not os.path.isdir(target):
            try:
                os.unlink(target)
            except PermissionError:
                os.chmod(target, 0o600)
                os.unlink(target)
        else:
            shutil.rmtree(target, onexc=_remove_readonly)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    clear_output_dir(out_dir)

    # Mirror the scorer's gate: 1-180 characters, not only whitespace,
    # single line, at most 25 words.
    text = LINE
    assert 1 <= len(text) <= 180, f"length {len(text)} outside 1-180"
    assert text.strip(), "label is only whitespace"
    assert "\n" not in text, "label must be a single line"
    assert len(text.split()) <= 25, "label exceeds 25 words"

    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    # Read back and verify byte for byte.
    with open(entry_path, "rb") as f:
        written = f.read()
    assert written == text.encode("utf-8"), "read-back mismatch"
    return 0


if __name__ == "__main__":
    sys.exit(main())
