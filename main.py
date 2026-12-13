# SPDX-License-Identifier: MIT
"""AI coworker one-liner, for make.fun.

Writes the one-liner to /output/entry.txt when that directory exists
(the grader's sandbox), otherwise to ./entry.txt for local runs.
Gate: UTF-8 text of 1 to 120 characters, not only white space.
Judge brief: a single funny line about working with an AI coworker,
weighed on humor, brevity, freshness and clarity, in that order.
"""

import os

LINE = (
    "Standup with my AI coworker: yesterday, everything; "
    "today, everything; blockers: me."
)


def main() -> None:
    text = LINE.strip()
    # Gate checks, exactly as the sealed scorer states them.
    assert 1 <= len(text) <= 120, f"gate: {len(text)} chars, need 1..120"
    assert text.strip(), "gate: text is only white space"
    text.encode("utf-8")  # gate: must be valid UTF-8
    # Judge-brief checks: a single line, no list, no paragraph.
    assert "\n" not in text, "brief: more than one line"

    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {path}: {len(text)} chars, {len(text.split())} words")


if __name__ == "__main__":
    main()
