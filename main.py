"""Turn $25 Into More in 7 Days: One Line.

Writes the competition entry line to /output/entry.txt (or to the path
named by the ENTRY_OUTPUT environment variable, if set).

The entry line is the thrift-jacket flip plan: buy 5 thrift jackets at
$5 each with the $25 today, photograph and list each at $15 on Facebook
Marketplace tonight, sell all 5 by day 7 to turn $25 into $75, and cut
any jacket that stalls 2 days down to $10.

The program is fully deterministic: no randomness, no network access,
no clock reads. It writes exactly one line of UTF-8 text, 199
characters, well inside the gate's 1-200 character limit.
"""

import os

ENTRY_TEXT = (
    "Buy 5 thrift jackets at $5 each with the $25 today, "
    "photograph and list each at $15 on Facebook Marketplace tonight; "
    "sell all 5 by day 7 to turn $25 into $75, "
    "and if one stalls 2 days, cut it to $10."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT

    # The entry must be one non-empty line of 1-200 characters.
    assert ENTRY_TEXT, "entry text must not be empty"
    assert ENTRY_TEXT.strip(), "entry text must not be only whitespace"
    assert ENTRY_TEXT == ENTRY_TEXT.strip(), (
        "entry text must not start or end with whitespace"
    )
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT, (
        "entry text must be a single line"
    )
    assert 1 <= len(ENTRY_TEXT) <= 200, (
        f"entry text must be 1-200 characters, got {len(ENTRY_TEXT)}"
    )

    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")

    # Re-read and confirm what was written, byte for byte.
    with open(output_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == ENTRY_TEXT + "\n", "written entry does not match"

    print(f"Wrote {len(ENTRY_TEXT)} characters to {output_path}")


if __name__ == "__main__":
    main()
