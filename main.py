"""One Line to Your Boss You'd Never Send entry."""

from pathlib import Path

ENTRY_LINE = (
    "Boss, when you called my finished report 'a great first draft' "
    "at 5 p.m. on Friday, I smiled while my soul quietly filed for unemployment."
)
OUTPUT_PATH = Path("/output/entry.txt")


def save_entry(text: str) -> None:
    """Write the entry where the grader reads it, when writable."""
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(text, encoding="utf-8")
    except OSError:
        # Printing below still delivers the line on read-only runs.
        pass


def main() -> None:
    # One unsent line only: no newline, comfortably under the limit.
    assert "\n" not in ENTRY_LINE, "entry must be a single line"
    assert len(ENTRY_LINE) <= 200, "entry must be at most 200 characters"
    save_entry(ENTRY_LINE)
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
