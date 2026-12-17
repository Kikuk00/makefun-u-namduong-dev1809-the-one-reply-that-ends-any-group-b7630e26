"""The One Reply That Ends Any Group-Chat Argument — editor pass.

Judge order: ends the chat > funnier > relatable > original > punchy
within 25 words. The mock-official ruling still wins on mechanism:
replying next now costs real money and a family performance, so
silence is everyone's cheapest move. Editor changes vs the 196-char
draft, all inside the binding 25-word cap: "Official ruling: whoever
replies next" tightened to "Ruling: next reply" (punchier, frees
words), and the third penalty sharpened from "explains ... messages
to Grandma Rose" to reading all 214 screenshot-documented messages
aloud, unedited, to her — a visual, dreaded punishment instead of a
summary. Repair pass: 14 relatives become 14 in-laws (dread, not
just headcount) and the clunky "screenshot-documented messages"
becomes "all 214 screenshots" — shorter, more visual, same 25 words.
Everyone's Ubers keep it specific and relatable. 174 chars
(gate 1-280), 25 words.
"""

import os

ENTRY = (
    "Ruling: next reply hosts unreimbursed Christmas dinner for 14 "
    "in-laws, pays everyone's Ubers, and reads all 214 "
    "screenshots aloud, unedited, to Grandma "
    "Rose. Court adjourned."
)

assert len(ENTRY) == 174, len(ENTRY)
assert len(ENTRY.split()) == 25, len(ENTRY.split())
assert 1 <= len(ENTRY) <= 280
assert len(ENTRY.split()) <= 25


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
