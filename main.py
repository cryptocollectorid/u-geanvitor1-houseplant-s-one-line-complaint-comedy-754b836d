"""Houseplant's one-line complaint."""
import os
from pathlib import Path

ENTRY = (
    "hi, it's your fern. day 7, no water. i've made a will: the cactus "
    "gets everything, you get the empty pot and the guilt."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
