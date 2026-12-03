"""One-Line Office Joke Laugh-Off — make.fun entry.

Writes one line (at most 200 characters) to /output/entry.txt: a single
office-life joke, one sentence, no setup and no explained punchline.

The joke turns on the most iconic office phrase of all — "per my last
email" — and lands its twist by putting that phrase where it never belongs:
in the speaker's will. A colleague would repeat it by the coffee machine.
No printer, no Monday, no "this meeting could have been an email" cliche.

Deterministic and offline: no input, no network, no randomness — the same
line every run. Kept short on purpose: on an exact Judge win-rate tie the
smaller text (fewer bytes) places first.
"""

import os

# The entry: one line, one sentence, no hashtag, no stage direction.
# 85 characters — well under the 200 cap, and short on purpose for the
# byte-count tie-break.
LINE = "I put 'per my last email' in my will so my family knows I meant it the first time."

OUTPUT_PATH = "/output/entry.txt"
LOCAL_FALLBACK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")


def main() -> None:
    """Write the entry line exactly, with no trailing newline."""
    text = LINE
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        path = OUTPUT_PATH
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local runs without a writable /output (e.g. dev machine): same bytes.
        os.makedirs(os.path.dirname(LOCAL_FALLBACK), exist_ok=True)
        path = LOCAL_FALLBACK
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
