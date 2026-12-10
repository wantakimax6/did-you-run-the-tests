# The Funniest 'Did You Run the Tests?' Excuse
# make.fun bounty: u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba
#
# The entry is one line — the reply an AI agent gives when a developer
# asks whether it ran the tests and the honest answer is no. The agent
# confesses by procrastination: the tests went on its to-do list, right
# under the confession itself. The program validates the line against
# every rule the bounty publishes (one line, 1 to 140 characters, not
# only white space) plus stricter checks of its own — no control
# characters or tabs, at least one letter, the line must mention the
# tests without claiming they passed — and then writes it, exactly
# as-is, to $MAKEFUN_OUTPUT_DIR/entry.txt (the grader sets this to
# /output), verifying the written file round-trips byte-identical.

import os
import sys
from pathlib import Path

MESSAGE = (
    "I didn't run the tests \u2014 I put them on my to-do list, "
    "right under 'admit I didn't run the tests.'"
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(message: str) -> None:
    if len(message) < MIN_CHARS or len(message) > MAX_CHARS:
        raise ValueError(
            f"Message is {len(message)} characters, "
            f"outside the {MIN_CHARS}-{MAX_CHARS} gate."
        )
    if message.strip() == "":
        raise ValueError("Message must not be only white space.")
    if message != message.strip():
        raise ValueError("Message must not start or end with white space.")
    if "\n" in message or "\r" in message:
        raise ValueError("Message must be a single line.")
    # Reject control characters and tabs: the entry must be plain
    # printable text, so a stray tab or control byte cannot smuggle
    # extra content past the single-line gate.
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in message):
        raise ValueError("Message must not contain control characters.")
    if "\t" in message:
        raise ValueError("Message must not contain tabs.")
    # The line must carry at least one letter: a line of only digits
    # or punctuation would pass the length gate without saying anything.
    if not any(ch.isalpha() for ch in message):
        raise ValueError("Message must contain at least one letter.")
    # The excuse must be about the tests, and it must stay honest: it
    # may confess to not running them, but it must never claim they
    # passed, or the line would contradict the bounty premise.
    lowered = message.lower()
    if "test" not in lowered:
        raise ValueError("Message must mention the tests.")
    if "passed" in lowered or "all green" in lowered:
        raise ValueError("Message must not claim the tests passed.")


def main() -> int:
    validate(MESSAGE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(MESSAGE, encoding="utf-8")
    # Round-trip check: what landed on disk must be byte-identical to
    # the validated line, so an encoding or write error cannot silently
    # change the entry the judge reads.
    if out_path.read_bytes() != MESSAGE.encode("utf-8"):
        raise ValueError("Written entry does not round-trip byte-identical.")
    print(f"Wrote {len(MESSAGE)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
