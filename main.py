"""One Sentence to Grow AgentQuest.

Writes a single growth-pitch sentence to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib only,
no network access.
"""

import os

SENTENCE = (
    "Show a streak badge on the profile that unlocks to mint at 3, 7, "
    "and 30 daily check-ins and every 30 days after, so each check-in "
    "visibly advances the next mint and a missed day resets the count "
    "to zero."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
