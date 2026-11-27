import os
import sys
from pathlib import Path


def count_non_empty_lines(file_path: Path) -> int:
    if not file_path.exists():
        raise FileNotFoundError(f"Input file not found: {file_path}")
    if not file_path.is_file():
        raise IsADirectoryError(f"Not a file: {file_path}")

    count = 0
    with file_path.open("r", encoding="utf-8-sig") as handle:
        for line in handle:
            if line.strip():
                count += 1
    return count


def main() -> int:
    try:
        max_lines = int(os.getenv("MAX_LINES_WARN", "1000"))
        if max_lines < 0:
            raise ValueError("MAX_LINES_WARN cannot be negative")
    except ValueError as exc:
        print(f"Invalid configuration: {exc}", file=sys.stderr)
        return 2

    if len(sys.argv) < 2:
        print("Usage: python line_check.py <path-to-file>", file=sys.stderr)
        return 2

    target = Path(sys.argv[1])
    try:
        total = count_non_empty_lines(target)
    except UnicodeDecodeError:
        print(f"Error: {target} is not UTF-8 text", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"Non-empty lines: {total}")
    if total > max_lines:
        print(f"Warning: exceeded threshold ({max_lines})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
