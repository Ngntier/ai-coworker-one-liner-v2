import os
from pathlib import Path

ENTRY = "My AI coworker left 47 review comments on my code, then approved its own PR while I read them."
OUTPUT_NAME = "entry.txt"


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_NAME).write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
