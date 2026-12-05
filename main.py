"""Write the poem to /output/entry.txt (absolute path, stdlib only).

Deterministic: the poem is a single string constant, so every run
produces byte-identical output. No network, no randomness, no
timestamps, and nothing is written into the entry repository.
"""

import os
from pathlib import Path

POEM = """Drafts

I typed it at 2 a.m. —
I miss you —
then watched the cursor blink
until the words went cold.

I never sent it.
I sent good morning instead,
a small, safe lie,
with the kettle on.

Between us there is a drawer
full of almosts:
the apology folded small,
the truth with its shoes off,
the question I keep asking
a screen that never answers.

If you ever wonder
what I meant to say,
it was this, always this:
come back. Stay. I'm sorry.
I never learned how to press send
on anything that mattered.
"""

OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(text: str) -> str:
    """Return the poem unchanged after a basic sanity check."""
    if not text or not text.endswith("\n"):
        raise ValueError("poem must be non-empty and end with a newline")
    return text


def write_entry(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    # Validate first, then write the exact poem text to the entry file.
    entry = validate_entry(POEM)
    write_entry(OUTPUT_PATH, entry)


if __name__ == "__main__":
    main()
