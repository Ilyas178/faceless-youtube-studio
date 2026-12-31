#!/usr/bin/env python3
"""Check title lengths or a voiceover script.

  check_text.py titles FILE         one title per line, must be under 60 characters
  check_text.py script FILE [WPM]   length, [VERIFY] marks, headings (default 150 wpm)

Exits with 1 if something needs fixing.
"""
import re
import sys

TITLE_LIMIT = 60


def check_titles(text):
    ok = True
    for title in filter(None, (line.strip() for line in text.splitlines())):
        good = len(title) < TITLE_LIMIT
        ok = ok and good
        print(f"{'OK  ' if good else 'LONG'} {len(title):3}  {title}")
    return ok


def check_script(text, wpm):
    lines = text.splitlines()
    marks = [n for n, line in enumerate(lines, 1) if "[VERIFY" in line.upper()]
    headings = [n for n, line in enumerate(lines, 1) if re.match(r"\s*#{1,6}\s", line)]
    words = len(re.sub(r"\[VERIFY[^\]]*\]", "", text, flags=re.I).split())
    seconds = round(words / wpm * 60)
    print(f"Words: {words}")
    print(f"Running time at {wpm} wpm: {seconds // 60}:{seconds % 60:02}")
    print(f"[VERIFY] left on lines: {marks or 'none'}")
    print(f"Headings on lines: {headings or 'none'}")
    return not marks and not headings


def main():
    args = sys.argv[1:]
    if len(args) not in (2, 3) or args[0] not in ("titles", "script"):
        sys.exit(__doc__)
    with open(args[1], encoding="utf-8-sig") as handle:
        text = handle.read()
    if not text.strip():
        sys.exit("The file is empty.")
    if args[0] == "titles":
        ok = check_titles(text)
    else:
        wpm = int(args[2]) if len(args) == 3 else 150
        if wpm <= 0:
            sys.exit("WPM must be above 0.")
        ok = check_script(text, wpm)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
