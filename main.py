"""Assembling a single Indonesian one-liner about how people rank water.

The trick here is misdirection by inventory. The program opens by
stating a flat equivalence, then lists three kinds of water side by
side so the reader notices the contradiction on their own: the cheap
one gets suspicion, the bottled one gets respect, and the one that
falls from your own eyes gets no price at all. Nothing in the code
explains the joke; the ordering of the three examples does the work.
"""

from pathlib import Path


class LineComposer:
    """Builds the entry line from its three contrasting clauses."""

    _OPENING = "Semua air sama, cuma nasibnya beda: "
    _CLAUSES = (
        "air keran dicurigai",
        "air mineral dihargai",
        "air mata tak ternilai",
    )

    def compose(self) -> str:
        body = ", ".join(self._CLAUSES)
        return self._OPENING + body + "."


class EntrySink:
    """Writes one line to a file, creating parent folders as needed."""

    def __init__(self, destination: str) -> None:
        self._path = Path(destination)

    def store(self, text: str) -> None:
        self._path.parent.mkdir(parents=True, exist_ok=True)
        self._path.write_text(text, encoding="utf-8")


def _looks_sane(text: str) -> bool:
    """Cheap sanity pass: non-empty, one sentence, ends with a full stop."""
    stripped = text.strip()
    return bool(stripped) and stripped.endswith(".") and "\n" not in stripped


def run() -> None:
    line = LineComposer().compose()
    if not _looks_sane(line):
        raise ValueError("composed line failed its sanity pass")
    EntrySink("/output/entry.txt").store(line)
    print(line)


if __name__ == "__main__":
    run()
