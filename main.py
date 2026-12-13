from pathlib import Path


LINE = "My AI coworker filed my expense report under emotional damages: printer."


def main() -> None:
    """Write the single entry line, newline-terminated, as UTF-8."""
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
