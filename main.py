#!/usr/bin/env python3
"""Write one line of advice for someone starting over to /output/entry.txt."""

import os

ADVICE = "Start with the smallest thing you can finish today, and let that one win carry you into tomorrow."


def main() -> None:
    # Self-check gate: one sentence, 1-120 UTF-8 characters, one line.
    assert 1 <= len(ADVICE.encode("utf-8")) <= 120, "advice must be 1-120 chars"
    assert ADVICE.count(".") == 1 and "\n" not in ADVICE, "advice must be one line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of /output, never the directory itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ADVICE)


if __name__ == "__main__":
    main()
