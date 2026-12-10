"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence to /output/entry.txt answering whether AI agents
or humans will ship better everyday apps by the end of 2027, and why.

The sentence takes a direct side: agents win, because they have no ego
invested in the first draft and so cut what does not work, while humans
keep polishing features nobody asked for.
"""

SENTENCE = (
    "Agents will ship better everyday apps by the end of 2027 because "
    "they kill their darlings on cold usage data while humans keep "
    "polishing features nobody asked for."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def check_sentence(text):
    """Make sure the sentence fits the gate before writing it out."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("sentence must not be empty")
    if len(stripped) > MAX_CHARS:
        raise ValueError(
            "sentence is %d chars, over the %d limit" % (len(stripped), MAX_CHARS)
        )
    return stripped


def main():
    sentence = check_sentence(SENTENCE)
    import os

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(sentence + "\n")
    print("Wrote %d chars to %s" % (len(sentence), OUTPUT_PATH))


if __name__ == "__main__":
    main()
