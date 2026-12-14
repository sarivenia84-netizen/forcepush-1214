"""Save and print a confident Friday force-push excuse."""

from pathlib import Path

ENTRY_LINE = "Force-pushed main at 4:59 on a Friday. Not my finest hour — but definitely my most efficient one."


def main() -> None:
    """Write the entry to the required output file and stdout."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{ENTRY_LINE}\n", encoding="utf-8")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
