import os
from pathlib import Path


# Kept saved, never sent: the ex's unsent draft.
WORD = "Draft"


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", Path(__file__).resolve().parent))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(WORD, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
