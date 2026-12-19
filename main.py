import os
from pathlib import Path

FORMULA = (
    "100g coarse coffee (sea-salt grind) + 1000g cold water; steep 16h chilled, "
    "strain gently, dilute 1:1. Secret: never squeeze the grounds — that presses out bitterness."
)


def main() -> None:
    assert len(FORMULA) <= 180, len(FORMULA)
    out_dir = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(FORMULA + "\n", encoding="utf-8")
    print(FORMULA)


if __name__ == "__main__":
    main()
