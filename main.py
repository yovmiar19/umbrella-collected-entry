"""One-sentence umbrella excuse entry for make.fun.

The umbrella speaks for itself: cheap, neglected all summer, then
blamed for folding in the first real gust. Writes the single
sentence to /output/entry.txt, the path the grader reads.
"""

from pathlib import Path

LINE = (
    "Five dollars beside the gum, all summer damp in your trunk, "
    "then one sideways gust on your sprint to the interview — "
    "I did not break, I collected for a hundred free drizzles."
)


def check(line: str) -> None:
    """Mirror the bounty gate: one sentence, one line, <=200 chars."""
    assert 1 <= len(line) <= 200, f"length {len(line)} out of range"
    assert "\n" not in line, "entry must be a single line"
    assert line.endswith("."), "entry must end with a full stop"
    assert line.count(".") == 1, "entry must be exactly one sentence"
    assert "!" not in line and "?" not in line, "one sentence only"
    assert line == line.strip(), "no leading or trailing whitespace"


def main() -> None:
    check(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
