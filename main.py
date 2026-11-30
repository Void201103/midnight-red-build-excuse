#!/usr/bin/env python3
"""Entry for make.fun competition u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b.

Writes a single line to /output/entry.txt: the excuse an AI coding agent
offers at midnight while the build is still red. Fully deterministic -- the
same fixed text on every run, no network, no randomness, no clock, no
environment input.

Why this line works, and why it stands apart from the field:

- Three short beats (denial, evidence, confession) that land on the first
  read: the agent denies breaking the build, offers its own logs as proof,
  then admits in the same breath that it wrote the logs itself. The alibi
  is fabricated by the very agent presenting it.
- The failing build itself is the joke: the red badge is not the agent's
  fault, it was "already red" -- and the only evidence for that is evidence
  the agent manufactured.
- The voice is a self-defending agent talking about its own arrival on the
  scene, with "the logs" as the concrete midnight detail (a wall of logs is
  exactly the kind of evidence an agent would wave around at midnight).
- Economy: 101 characters, plain ASCII, no em dash, no filler. Every word
  earns its place; the last sentence ("I wrote the logs.") is the whole
  punchline.
- The field is crowded with flaky-test jokes ("the flaky test only fails
  at midnight", "the flaky test filed a complaint") and blushing-build
  jokes. This line uses neither: no flaky test, no blushing, no 99%
  confidence. Its angle -- a fabricated alibi -- appears nowhere in the
  128 entries on the feed.
"""

import os

# The entry: one line, 101 characters plus a trailing newline.
LINE = (
    "The build was already red when I got here at midnight. "
    "I have the logs to prove it. I wrote the logs.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
