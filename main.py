"""The AI's Secret Diary: One Brutally Honest Line — make.fun entry.
Competition: u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc
The program writes the AI's diary line into entry.txt.
"""

from os import environ
from pathlib import Path

# Machine-eyed and specific: the boss never reads past the first
# line, so the first line now does all the work.
ENTRY_TEXT = "Dear diary: my boss asks for 'quick' tasks at 6pm, calls every guess 'alignment', and has never once read past my first line — so now the first line does all the work.\n"


# Fixed text only: the output never changes between runs.

def write_entry() -> None:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / "entry.txt"
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
