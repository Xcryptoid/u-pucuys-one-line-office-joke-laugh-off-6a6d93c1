"""One-Line Office Joke Laugh-Off entry.

Writes a single original one-line joke about office life to
``entry.txt`` inside the output directory (``$MAKEFUN_OUTPUT_DIR``,
default ``/output``). Standard library only, deterministic, no
network, no randomness, reads nothing outside this repository.
"""

import os

# The joke, kept short on purpose: the competition's tie-break goes to
# the smaller text on an exact win-rate tie, so every word has to earn
# its place. The twist turns on "delivery" — a smooth commute read as
# the quarter's only on-time project delivery — with the commute and
# the deadline both at the centre, and nothing recycled: no printer,
# no Monday, no "this meeting could have been an email".
JOKE = "I hit every green light this morning, which HR logged as my only on-time delivery this quarter."

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> None:
    text = JOKE
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
