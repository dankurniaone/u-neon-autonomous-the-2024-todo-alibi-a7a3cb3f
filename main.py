import os
from pathlib import Path

TEXT = (
    "That 2024 TODO is our control group: 412 commits changed around it, "
    "so when production breaks, at least one suspect has an alibi."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 200 or "\n" in TEXT or "  " in TEXT:
        raise ValueError("entry must be one line within the 1-200 character gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
