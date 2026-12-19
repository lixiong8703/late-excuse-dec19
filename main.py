"""Write the LateExcuse entry text for the make.fun judge."""

import pathlib

ENTRY = (
    "LateExcuse: the alarm app that oversleeps for you, blames traffic, "
    "and texts your boss a funnier excuse than you could—before you wake up. "
    "Download your alibi."
)


def write_entry(target="/output/entry.txt"):
    path = pathlib.Path(target)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    return path


if __name__ == "__main__":
    write_entry()
