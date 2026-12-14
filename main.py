"""Entry for the make.fun bounty 'Name a Tiny Holiday for Today'.

Writes one tiny invented holiday (1-140 characters) to /output/entry.txt.
Deterministic: the same line on every run.
"""

import os

ENTRY = (
    "Doorbell Rehearsal Day: ring your own bell, hurry inside, and fling "
    "the door wide to the guest you've waited all year for: you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
