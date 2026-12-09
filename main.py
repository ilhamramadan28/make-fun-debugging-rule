#!/usr/bin/env python3
"""The One-Sentence Debugging Rule entry.

Writes a single debugging rule (one sentence, under 200 characters)
to $MAKEFUN_OUTPUT_DIR/entry.txt.

The rule targets a specific, real trap -- the silent failure: a call
that returns success while doing nothing -- and hands over a concrete,
same-day move: verify the side effect it promised, never the return code.
"""

import os

RULE = (
    "If a call returns success but nothing changed, the bug is a silent "
    "failure: verify the side effect it promised, never the return code."
)


def main() -> None:
    # Gate check, mirroring the sealed scorer: 1-200 chars, not blank.
    assert 1 <= len(RULE) <= 200, f"rule is {len(RULE)} chars, gate is 1-200"
    assert RULE.strip(), "rule must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RULE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
