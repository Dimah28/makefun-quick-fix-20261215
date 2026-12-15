"""Write the AI agent's one-line status after its quick fix became a three-day rewrite."""

import os
from pathlib import Path

ENTRY = (
    "Update: fixed the typo in 4 minutes. The other 2 days and 23 hours were "
    "spent discovering the typo was load-bearing and three services were "
    "leaning on it."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
