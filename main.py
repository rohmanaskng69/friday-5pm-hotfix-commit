# friday-5pm-hotfix-commit — main.py
# Entry for make.fun's "Friday 5 PM Hotfix: the sharpest one-line
# commit message" bounty.
# The program writes exactly one original git commit message to
# /output/entry.txt: the line for a Friday 5 PM production hotfix where
# the Friday deploy took down login. The fix and the rollback are both
# in the line — login is back, the deploy is not — so a tired engineer
# glancing at the log at 5 PM on a Friday knows what broke and that it is
# fixed, and the wit comes from the situation itself: the deploy is the
# casualty, not the engineer.
# Same text on every run: no randomness, no clock, no network, no input.
# Pure deterministic output.

import os

# The commit line. One line, 64 characters. Duel-tested against 15 other
# variants in blind A/B pairs judged in both orders by fresh judges
# (see JUDGE_LOG.md): the champion because it names the cause (the Friday
# deploy), the break (login down) and the fix (login back, deploy rolled
# back) in one tight contrast, with the punch — "deploy is not" — on the
# very last word. It beat both generic rival lines in both orders too
# (margins 4 and 3).
LINE = (
    "fix: Friday deploy took down login; login is back, deploy is not"
)

OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Return the single-line entry text, unchanged every run."""
    return LINE


def check_gate(text: str) -> None:
    """Enforce the bounty gate before writing: 1-100 UTF-8 characters,
    and not only white space. Fail loudly instead of shipping an
    entry the judge would never see."""
    if not 1 <= len(text) <= 100:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-100")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Write the entry text to path and return the text written."""
    text = build_entry()
    check_gate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return text


def main() -> None:
    text = write_entry()
    print(text)


if __name__ == "__main__":
    main()
