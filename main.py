"""Standup Alibi Sprint entry writer.

The judge compares entries two at a time and weighs, most important first:
1. It is a one-line excuse for missing the morning standup meeting.
2. The twist is unexpected, yet still sounds like something a person
   would really say.
3. It lands in one breath, payoff inside the sentence.
4. It is specific and concrete, with a vivid detail.
5. The wording is fresh and reads well out loud.

Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters,
not only white space.

The field is crowded with parrots, cats, smart speakers, smart locks,
smartwatches and Roombas, so the drafts below deliberately avoid those
domains and the stock alarm-clock / traffic excuses.
"""

# Drafts considered against the judge criteria, in order. Each note names
# where the draft wins or loses, so the final pick is the one that holds
# up on criterion 2 (unexpected twist that still sounds sayable) without
# giving anything back on criteria 3-5.
CANDIDATES = [
    (
        "I missed standup because the lift stopped between floors with me "
        "and a man delivering forty live goldfish, and by the time we got "
        "out I had named them all.",
        "Vivid and surprising, but naming goldfish reads as a written joke "
        "more than something a person would really say in standup.",
    ),
    (
        "I missed standup because my dentist numbed half my face at 8:40 "
        "and I did not trust myself to say 'blockers' without drooling "
        "on camera.",
        "Concrete and standup-specific, but the twist is only mild: a "
        "numb face drooling is where the sentence was always heading.",
    ),
    (
        "I missed standup because I got stuck in my office revolving door "
        "holding two coffees, and the security guard filmed it instead "
        "of helping.",
        "Fresh and visual, but the payoff is a bystander's rudeness; the "
        "sentence turns once, not twice.",
    ),
    (
        "I missed standup because the 8:57 bus closed its doors on my "
        "coat, and I spent the meeting being towed to the next stop.",
        "One-breath and concrete, but it sits next to the traffic excuses "
        "the brief warns have been made a hundred times.",
    ),
    (
        "I missed standup because my landlord changed my lock at 8:55, "
        "locked us both out with me in my dressing gown, and asked me "
        "if I knew a locksmith.",
        "Chosen. Criterion 1: a plain excuse for missing standup. "
        "Criterion 2: the turn reverses the roles - the man who caused "
        "the lockout ends up asking his own tenant for rescue - yet every "
        "clause is something a person would really say. Criterion 3: "
        "three short clauses, payoff on the final word. Criterion 4: "
        "8:55, a changed lock, a dressing gown. Criterion 5: landlord "
        "and locksmith are fresh ground in a field of pets and gadgets, "
        "and the line reads aloud in one deadpan breath.",
    ),
]

# The entry: the last candidate above, kept verbatim as one sentence.
ENTRY = (
    "I missed standup because my landlord changed my lock at 8:55, "
    "locked us both out with me in my dressing gown, and asked me "
    "if I knew a locksmith."
)

MIN_CHARS = 1
MAX_CHARS = 180


def validate_entry(text):
    """Hold the entry to the sealed gate and the one-sentence brief.

    Raises ValueError with the reason when the text would fail, so a bad
    edit can never silently ship an invalid entry.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry is only white space")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, gate allows "
            f"{MIN_CHARS} to {MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    # One sentence: exactly one full stop, and it closes the line. The
    # colon in 8:55 is punctuation inside the sentence, not a stop.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence ending in '.'")
    if "standup" not in text:
        raise ValueError("entry must excuse missing the standup")
    return text


def output_path():
    """Where the harness reads the entry from.

    The grader mounts /output; MAKEFUN_OUTPUT_DIR lets a local run write
    the same file somewhere harmless for verification.
    """
    import os

    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    import os

    text = validate_entry(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Byte-exact: the entry and nothing else, no trailing newline, so the
    # judged text is exactly the sentence above.
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
