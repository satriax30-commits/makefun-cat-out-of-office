"""Cat's Out-of-Office -- make.fun bounty entry.

The program writes one short, funny line to /output/entry.txt: the
out-of-office email auto-reply a cat sets up while its owner is away
on vacation. The line itself is the entry, so the program is
deliberately tiny and deterministic: it delivers those exact bytes,
nothing more, on every run.
"""

import os

# The entry, one beat in one read. Setup: the cat is the author and its
# human is on vacation. Punch: office filing applied to a cat habit --
# the email is filed under the couch, with the hair ties the cat hoards.
# No second gag, no stock trope (no keyboard walk, no knocked-off vase).
LINE = "I am the cat. My human is on vacation, so I have filed your email under the couch, with the hair ties."


def main():
    # The gate (RULES.txt): entry.txt must be UTF-8 text of 1 to 200
    # characters, not only white space. Refuse to write anything else
    # rather than ship an entry the gate would score 0.
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise ValueError("entry line fails the 1-200 character gate")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
