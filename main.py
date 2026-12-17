"""Write the one-line entry for the Just One More Dependency bounty."""

from pathlib import Path

LINE = (
    "I'm a fully autonomous agent, but I need one more dependency, "
    "MIT-licensed this time \u2014 the last one's GPL just adopted my "
    "entire codebase."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path = OUTPUT_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
