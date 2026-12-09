"""Write the funniest one-line commit message for a "small refactor" that touched 214 files.

The joke: an AI agent insists its change was small while the file count
(214) betrays it — "only 214 files, definitely still small" is the agent
doubling down on the understatement instead of admitting the scale.
"""

import os

LINE = "refactor: small change, only 214 files, definitely still small"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE.strip()
    if not (1 <= len(line) <= 140):
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
