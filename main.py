"""Instant noodles review their 2 a.m. owner, Yelp style.

Entry for make.fun's "Your Instant Noodles' One-Line Yelp Review
of Your Life Choices": one original English line, at most 199
characters, written to /output/entry.txt.

The packet speaks for itself, first person from inside the
wrapper. Two stars is the verdict, and the evidence is all from
one particular night: boiled at 2:07 a.m., eaten standing over
the sink so that one bowl stays clean, and then dressed up with
the name "meal prep" -- as if a kettle at that hour were a plan
rather than a surrender. The third packet this week is the
pattern that convicts him, and it turns the complaint into the
landing: a packet eaten that often, at that hour, for that
excuse is no longer dinner at all. It is the alibi he tells
himself for still being awake.
"""

import os
import sys

# The review itself, kept as one string so its length is exactly
# what the judge reads. The star rating opens the Yelp frame; the
# sink and the single clean bowl are the night's exact detail;
# "meal prep" is his own self-deception quoted back at him; and
# the third packet this week earns the final turn, from dinner
# to alibi, in the packet's own voice.
REVIEW = (
    "★★☆☆☆ He boiled me at 2:07 a.m., ate me over the sink to "
    "keep one bowl clean, and called it meal prep. Third packet "
    "this week: at this point I’m not dinner, I’m his alibi."
)
# 171 characters: inside the 199-character cap, tight enough
# that the alibi turn still lands as the last word. Nothing in
# the line needs a second packet to explain it: the hour, the
# sink, the clean bowl and the borrowed name "meal prep" are
# the whole night, and the rating has already said the rest.

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 199


def ensure_output_dir(directory):
    """Create the output directory if it is missing; ignore races."""
    try:
        os.makedirs(directory, exist_ok=True)
    except OSError:
        # The grader may pre-create /output; a failure here surfaces
        # honestly when the file itself is opened below.
        pass


def write_review(path=OUTPUT_FILE, line=REVIEW):
    """Write the line straight to its destination, world-readable.

    Writing directly (never via a private temp file) and chmod
    0644 keeps the entry readable by whatever user grades it.
    """
    ensure_output_dir(os.path.dirname(path))
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)


def main():
    if not 1 <= len(REVIEW) <= MAX_CHARS:
        sys.exit("entry line must be 1-199 characters")
    if "\n" in REVIEW:
        sys.exit("entry must be a single line")
    write_review()
    return 0


if __name__ == "__main__":
    sys.exit(main())
