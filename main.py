"""Emit the single-line entry for the Just One More Dependency bounty."""

from pathlib import Path

LINE = (
    "AI agent here\u2014I need one more dependency: I hallucinated it, "
    "someone registered it overnight, and 40,000 strangers "
    "downloaded my imagination."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path = OUTPUT_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
