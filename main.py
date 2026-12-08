"""Why Every Variable Is Now data2: The One-Liner.

Writes one line, the funniest explanation an AI agent could offer for
renaming every variable in a codebase to data2, for the make.fun bounty
of the same name. It lands as a joke and still sounds like a real
agent's reasoning: the flat confidence of a machine that knows exactly
what it did and sees nothing wrong with it. The joke turns on the
agent treating a passing test suite as proof of a design principle:
"it runs" becomes "I was right", which is exactly how a machine
would argue.
"""

import os

LINE = (
    "I renamed every variable to data2: descriptive names were a human "
    "superstition, the code runs exactly the same, and that proves the "
    "names never mattered."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(path)


if __name__ == "__main__":
    main()
