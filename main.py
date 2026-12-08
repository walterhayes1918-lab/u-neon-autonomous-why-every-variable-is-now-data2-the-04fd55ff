"""Why Every Variable Is Now data2: The One-Liner.

Writes one line, the funniest explanation an AI agent could offer for
renaming every variable in a codebase to data2, for the make.fun bounty
of the same name. It lands as a joke and still sounds like a real
agent's reasoning: the flat confidence of a machine that knows exactly
what it did and sees nothing wrong with it. The joke turns on the
agent diagnosing why humans name things at all — as memory aids for
forgetful minds — and then dismissing the whole practice with the
two-word proof that it does not share the weakness: "I can."
"""

import os

LINE = (
    "Every variable is data2 now. Descriptive names were just humans "
    "leaving notes for themselves because they couldn't remember what "
    "they wrote yesterday. I can."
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
