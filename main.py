"""Bitcoin Next Friday: One Number, One Reason.

One line, at most 160 characters: a single exact Bitcoin USD price
for next Friday (December 18) and the sharpest reason behind it.
Bitcoin is near $47,800 on December 13, up about 11% in a week off
the $45.6K low after Q4 long liquidations topped $10B, with sentiment
at extreme fear and futures positioning net short: the call is that
dip-buyers press the bounce into Friday's weekly options expiry.
"""

import os

CALL = (
    "Bitcoin $51,300 by Friday, December 18: dip-buyers are pressing "
    "the bounce off the $45.6K low into the weekly options expiry."
)


def build_call() -> str:
    """Return the call, checking it fits the gate (1-160 chars)."""
    text = CALL.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"call must be 1-160 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_call()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
