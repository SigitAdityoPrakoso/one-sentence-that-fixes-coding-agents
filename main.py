"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line, under 200 characters, to
/output/entry.txt. The line targets a broken verification loop:
agents claiming code works without ever running it.
"""

import os

SENTENCE = (
    "Never say code works until you have run it; "
    "paste the command, its exit code, and the output that proves it."
)


def main() -> None:
    sentence = SENTENCE.strip()
    assert 1 <= len(sentence) <= 200, len(sentence)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
