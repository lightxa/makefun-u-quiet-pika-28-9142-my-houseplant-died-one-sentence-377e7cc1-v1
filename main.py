"""A houseplant's excuse, in one sentence.

Joke logic: the plant pleads its case like a wronged defendant. The owner
outsourced care to an automatic timer, which flooded the pot every noon,
so the plant died of overwatering rather than neglect by thirst. The punch
line is wounded dignity: a houseplant calmly pointing out that it never
claimed to be a rice paddy, a plant that actually lives standing in water.
The excuse blames the owner's holiday arrangement, stays in the plant's
petty voice, and lands in a single clean sentence.
"""

ENTRY = (
    "In my defence, you left my life to a timer that flooded me every noon, "
    "and I have never once claimed to be a rice paddy."
)


def self_check(text: str) -> None:
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "entry must be 1 to 200 characters"
    assert text.strip(), "entry must not be only whitespace"
    lowered = text.lower()
    for cue in ("timer", "flooded", "rice paddy"):
        assert cue in lowered, f"missing cue: {cue}"
    assert text.endswith("."), "entry should end as one sentence"


def main() -> None:
    self_check(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
