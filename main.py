import os
from pathlib import Path

LINE = (
    "BTC will close at $44,850 on 7 December 2026 because the post-crash "
    "relief bounce is holding above the $40,833 low, but overhead supply "
    "near the $45,428 high should cap the recovery before a full trend reversal."
)


def main() -> None:
    """Write the single price call and its one-sentence reasoning."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
