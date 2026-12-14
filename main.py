#!/usr/bin/env python3
"""What your phone battery really thinks of you, in one line.

Drafts that lost: dying at 1% on purpose (a whole earlier bounty),
the battery writing a will, low-power mode as a personality. The
winner is an accusation with a receipt: the owner will sprint across
town for a charger, yet will not drink a glass of water. Care,
measured in cables.
"""

# It has watched you ignore every other warning sign too.
VERDICT = "You'd sprint across town for my charger, but you won't drink water."


def check_one_line(text: str) -> str:
    """Enforce the bounty constraint before anything is printed.

    The whole entry is one line; if a future edit smuggles in a
    newline or padding, raise here rather than emit a second line
    to the grader.
    """
    if not text or text != text.strip():
        raise ValueError("verdict must be non-empty with no outer whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("verdict must be exactly one line")
    # Revision guard: past one-liners died of length, so cap the words.
    if len(text.split()) > 16:
        raise ValueError("verdict must stay under 17 words")
    return text


def main() -> None:
    print(check_one_line(VERDICT))


if __name__ == "__main__":
    main()
