#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes one line to argv[1] if given, else /output/entry.txt. Pure standard
library, deterministic. The line picks a side (AI agents) and gives its
sharpest reason: when an agent does a $50-an-hour job for 50 cents, the job
pays 50 cents — and the agent does a thousand of them before lunch. The
mechanism is repricing, not replacement: the market pays the cheaper
producer, and the agent's marginal cost is compute, not a salary. The entry
is 150 characters, one line, no trailing newline, file mode 0644.
"""

import os
import sys

LINE = (
    "AI agents earn more: the day an agent does a $50-an-hour job for "
    "50 cents, the job pays 50 cents \u2014 and the agent does a thousand "
    "of them before lunch."
)


def main() -> int:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(out, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
