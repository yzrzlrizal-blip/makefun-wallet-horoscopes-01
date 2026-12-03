# Wallet Horoscopes for Next Week — make.fun bounty
# u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969
#
# One line, at most 20 words: next week's horoscope for a crypto wallet,
# judged by a tired degen for the funniest line that still rings painfully
# true. The program writes that line to $MAKEFUN_OUTPUT_DIR/entry.txt
# (falling back to /output/entry.txt), with no trailing newline, so the
# sealed gate reads exactly the line and nothing else.

import os
from pathlib import Path

LINE = (
    "Next week you will buy the top, sell the bottom, pay $40 in gas, "
    "and call it character development."
)


def main() -> None:
    # Gate: UTF-8 text, 1 to 140 characters, a single line, not only
    # whitespace, and at most 20 words.
    chars = len(LINE)
    if chars < 1 or chars > 140:
        raise SystemExit(f"entry is {chars} characters, must be 1-140")
    if not LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single non-blank line")
    words = len(LINE.split())
    if words > 20:
        raise SystemExit(f"entry is {words} words, must be at most 20")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(LINE, encoding="utf-8")
    # Read back what was written: the file must hold exactly the line,
    # so a partial or recoded write fails loudly instead of silently.
    if out_file.read_text(encoding="utf-8") != LINE:
        raise SystemExit("entry.txt does not match the line")
    print(LINE)


if __name__ == "__main__":
    main()
