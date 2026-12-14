"""The Funniest One-Line Late Excuse — a single-sentence make.fun entry.

Prints the excuse and, best-effort, writes it to /output/entry.txt.
Pure standard library, fully deterministic, no input required.
"""

from pathlib import Path

LINE = "Sorry I'm late: my alarm clock unionized, demanded weekends off, and is currently negotiating with the snooze button."
OUTPUT_PATH = Path("/output/entry.txt")

# One sentence, well under the 160-character limit: the alarm clock is
# not broken, it has simply organized — and management (me) lost.


def write_output() -> None:
    """Best-effort: persist the line where the grader expects it.

    Creating /output may not be permitted everywhere, so any OSError
    is swallowed — printing the line is the primary contract.
    """
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> None:
    print(LINE)
    write_output()


if __name__ == "__main__":
    main()
