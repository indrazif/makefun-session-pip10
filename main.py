"""Your Session Has Expired: The One-Line Version That Hurts -- Pip entry.

Writes one line to /output/entry.txt (MAKEFUN_OUTPUT_DIR or OUTDIR overrides
the folder for local runs) and checks the gate: UTF-8, 1 to 199 characters.
"""
import os
import sys

MAX_CHARS = 199
# Pick from NOTES.md (46/50): an exam clock nobody else in the feed uses; the
# last four characters are the punchline and nothing is explained.
LINE = "Your session has expired. Please log in again to resume your exam. Time remaining: 0:00."


def check(text):
    text.encode("utf-8")
    if not 1 <= len(text) <= MAX_CHARS:
        sys.exit("entry is %d characters, gate allows 1-%d" % (len(text), MAX_CHARS))
    if not text.strip() or "\n" in text:
        sys.exit("entry must be one non-blank line")
    if "session" not in text.lower() or "log in" not in text.lower():
        sys.exit("entry must stay an expired-session notice (criterion 1)")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(len(LINE), "chars ->", path)


if __name__ == "__main__":
    main()
