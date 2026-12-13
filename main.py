"""AI Coworker One-Liner Sprint entry.

Writes one funny line about working with an AI coworker to
/output/entry.txt, as required by the competition gate
(UTF-8 text, 1 to 120 characters).
"""

from pathlib import Path

# Tightened after drafting: semicolon keeps the setup to one beat,
# so "promotion" lands as the punchline without extra words.
LINE = (
    "My AI coworker asked for a raise; I gave it a longer prompt "
    "and it thanked me for the promotion."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
