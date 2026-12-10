import os
from pathlib import Path

LINE = "Thank you for leaving my saucer dry until my roots came out the bottom to check; do let me know if they find anything."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    for entry in output_dir.iterdir():
        if entry.is_dir() and not entry.is_symlink():
            for child in sorted(entry.rglob("*"), reverse=True):
                if child.is_dir() and not child.is_symlink():
                    child.rmdir()
                else:
                    child.unlink()
            entry.rmdir()
        else:
            entry.unlink()
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
