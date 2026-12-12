import os
from pathlib import Path

LINE = "Miso ate a $3 hair tie at midnight; the emergency vet charged $480 to give it back, and now I'm the one wearing the cone."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
