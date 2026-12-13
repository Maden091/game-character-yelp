#!/usr/bin/env python3
"""One-line Yelp review, written by the game character about the player.

The bounty is a single line, so this program does exactly one thing:
print that line and exit. The joke was picked from a shortlist of
player sins (cutscene skipping, raw-potato boss fights, save-scumming
conversations). Potion hoarding won because almost every player has
finished a game with an inventory full of elixirs saved "for later" --
and the review gets to report that later never came.
"""

# The review itself. Stars first, like a real Yelp post; the numbers
# (200 hours, 9,999 potions) do the specificity work, and the last
# four words are the punchline.
REVIEW = (
    "★☆☆☆☆ — 200 hours of my backstory skipped, "
    "9,999 potions hoarded “for later,” and he still died holding "
    "every single one: later never came."
)


def check_one_line(text: str) -> str:
    """Enforce the bounty constraint before anything is printed.

    A stray newline or padding whitespace would turn the entry into
    two lines (or a malformed one) at grading time, so fail loudly
    here instead of printing a broken review.
    """
    if not text or text != text.strip():
        raise ValueError("review must be non-empty with no outer whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be exactly one line")
    return text


def main() -> None:
    print(check_one_line(REVIEW))


if __name__ == "__main__":
    main()
