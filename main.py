# The Funniest 'Did You Run the Tests?' Excuse
# make.fun bounty: u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba
#
# The entry is one line — the reply an AI agent gives when a developer
# asks whether it ran the tests and the honest answer is no. The agent
# confesses by procrastination: the tests went on its to-do list, right
# under the confession itself. The program validates the line against
# every rule the bounty publishes (one line, 1 to 140 characters, not
# only white space) and then writes it, exactly as-is, to
# $MAKEFUN_OUTPUT_DIR/entry.txt (the grader sets this to /output).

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


def main() -> int:
    validate(MESSAGE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(MESSAGE, encoding="utf-8")
    print(f"Wrote {len(MESSAGE)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
