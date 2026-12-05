#!/usr/bin/env python3
"""Write one original poem to /output/entry.txt for the make.fun contest
"A Poem for the Last Message You Never Sent".

The poem lives in this file as a constant and is written out exactly the
same on every run. The program only uses the standard library, never
touches the network, never reads any input, never looks at the clock, and
never uses randomness, so two runs produce byte-identical output. Before
writing, it checks the contest gates itself (text must be valid UTF-8,
between 1 and 1000 characters, and more than just whitespace) and stops
with an error message if the poem fails, rather than writing an entry
that would be rejected.
"""

import os
import sys

# Deterministic by design: no input, no clock, no dice — the same poem, every time.

POEM = """For Who You Were

It took four summers to finish it,
the whole of it, what I owed you,
and the part where I asked you to stay.
This morning I went to send it.

But you don't live in that city anymore.
You don't answer to that name.
The person this was written for
has moved out of herself, and left
no forwarding address.

So it stays, unsent, in my hands:
a letter addressed to a house
that no longer stands, the words
still warm, and no one left to read them."""

# Gate accepts 1 to 1000 characters.
CHAR_LIMIT = 1000


def main() -> int:
    text = POEM
    if len(text) > CHAR_LIMIT:
        print(
            f"error: poem is {len(text)} characters, over the {CHAR_LIMIT} limit",
            file=sys.stderr,
        )
        return 1
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: poem is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    if not text.strip():
        print("error: poem is empty or whitespace only", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
