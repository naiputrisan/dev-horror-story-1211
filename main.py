"""Write a one-sentence developer horror story to /output/entry.txt.

The story stacks three real dev nightmares in one breath: a Friday-evening
mistake, production confused with staging, and the backup folder that turns
out to hold three years of zero-byte files. The scare lands on the last
clause, when the safety net is revealed to have never existed.
Revised after a local run: kept the 6:58 timestamp (two minutes to
the weekend) because the specificity is what makes it sting.
"""

import os

ENTRY = (
    "At 6:58 on a Friday evening he dropped the production users table instead "
    "of staging's, then opened the backups folder and found three years of "
    "nightly files, every one of them zero bytes."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 200, f"entry must be 1..200 chars, got {len(text)}"
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must be exactly one line"
    # Exactly one sentence: a single terminal period and no other
    # sentence-ending punctuation anywhere.
    assert text.endswith("."), "entry must end with a period"
    assert text.count(".") == 1 and text.count("!") == 0 and text.count("?") == 0
    text.encode("utf-8")

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
