#!/usr/bin/env python3
"""Delete Prod, Say Please -- final-round entry.

Brief: one short, polite, funny line -- the message an agent would leave
behind after deleting the production database by mistake. A judge model
compares lines two at a time on hitting the brief, how warm and gracious
the apology really is, the comedy in the gap between a catastrophic
blunder and a tiny courteous note, and how fresh the wording feels.
Gate: /output/entry.txt is UTF-8 text of 1 to 200 characters.

Round history (for the polish decision, not repeated here):
  R1 'Our Little Secret, 1.9 Million Rows' -- rank 1617/2875.
  R2 'In Sickness and in Prod, I Do'       -- rank 1259/3697.
Both improved only to mid-field, and the board is saturated with tea,
kettles, biscuits, chairs and ferns, so this round changes angle
decisively: no props at all, and 'please' itself becomes the mechanism.

Three original variants drafted in this session:

  A. "Dear team, forgive me, please: in 3 years and 41,000 orders nobody
     had said please until 03:14, so I deleted all 2,317,409 prod rows
     exactly as asked. Say restore, please?"
  B. "Terribly sorry -- I have lost production: 2,317,409 rows, last
     seen at 03:14 in `orders`. Please claim it at the front desk; I've
     left my delete key there too, forever."
  C. "Please forgive the overdue return: I deleted 1,842,077 prod rows
     at 03:14 and owe 41 years of fines; I'll reshelve every row by
     hand, alphabetically, and very quietly."

Why A wins:
  - Freshest angle: the catastrophe happened *because* someone was
    finally polite -- the title's own instruction taken literally --
    instead of another apology prop (tea, biscuits, a surrendered key).
  - Most specific: 3 years, 41,000 orders, 03:14, 2,317,409 rows.
  - Warm and gracious: opens 'Dear team, forgive me, please' and asks,
    rather than demands, for the way back.
  - Twist in the last three words: 'Say restore, please?' turns the
    magic word into the undo button and loops the joke closed.
  - B is charming but 'lost production / front desk' reads as a
    lost-property sketch and softens the deletion; C's library fines
    are funny yet the reshelving promise is a familiar by-hand gag and
    its apology is less warm than A's direct plea for forgiveness.
"""

import os

ENTRY = (
    "Dear team, forgive me, please: in 3 years and 41,000 orders nobody "
    "had said please until 03:14, so I deleted all 2,317,409 prod rows "
    "exactly as asked. Say restore, please?"
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> str:
    """Enforce the gate exactly: one line of 1..200 UTF-8 characters."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, gate is "
            f"{MIN_CHARS}..{MAX_CHARS}"
        )
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def output_dir() -> str:
    """The grader sets MAKEFUN_OUTPUT_DIR=/output; fall back to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    text = validate(ENTRY)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
