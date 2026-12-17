"""The umbrella files its own missing-person report."""

import os
from pathlib import Path

STATEMENT = (
    "I didn't vanish in the rain \u2014 you left me dripping in taxi 482 "
    "at 6:10, and the driver now opens me like he paid for me."
)


def file_statement() -> Path:
    assert len(STATEMENT) <= 280, f"statement is {len(STATEMENT)} chars, cap is 280"
    out_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(STATEMENT + "\n", encoding="utf-8")
    return entry


if __name__ == "__main__":
    file_statement()
