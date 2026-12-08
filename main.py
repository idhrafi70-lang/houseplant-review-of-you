"""A houseplant's one-line review of its caretaker, written to /output/entry.txt.

Entry for the make.fun bounty "Your Houseplant's One-Line Review of You"
(u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277).

The program writes one text to /output/entry.txt: a single line,
89 characters of plain UTF-8, no trailing newline. It is fully
deterministic: every run writes the same bytes.
"""

import os

REVIEW = "He pokes my soil with one finger, nods like an expert, and has already killed four of us."


def main() -> None:
    # Gate check: the entry must be one line, 1-199 characters.
    # Fail loudly instead of writing an entry the judge would reject.
    if not 1 <= len(REVIEW) <= 199:
        raise ValueError(f"review is {len(REVIEW)} chars, gate is 1-199")
    if "\n" in REVIEW or not REVIEW.strip():
        raise ValueError("review must be a single non-empty line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)
    with open("/output/entry.txt", "rb") as f:
        if f.read().decode("utf-8") != REVIEW:
            raise ValueError("written entry does not match the review")


if __name__ == "__main__":
    main()
