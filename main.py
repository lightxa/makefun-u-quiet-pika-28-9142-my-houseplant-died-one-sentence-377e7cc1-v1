#!/usr/bin/env python3
"""Houseplant excuse, one sentence.

The joke turns on misplaced blame: the owner automated watering with a
timer, the timer flooded the plant daily, and the plant's defence is that
it never claimed to be a rice paddy, a plant that actually wants flooding.
"""

ENTRY = (
    "In my defence, you left my life to a timer that flooded me every noon, "
    "and I have never once claimed to be a rice paddy."
)


def self_check():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.endswith(".")
    assert ENTRY.count(".") == 1, "entry must be one sentence"
    assert "rice paddy" in ENTRY
    assert "\n" not in ENTRY


def write_entry():
    for path in ("/output/entry.txt", "./entry.txt"):
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or the current directory")


def main():
    self_check()
    write_entry()


if __name__ == "__main__":
    main()
