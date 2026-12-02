"""Standup Alibi Sprint -- make.fun entry (rank push rewrite).

Writes one sentence to /output/entry.txt: an excuse for missing the
morning standup. The judge weighs, most important first:
1. It is really an excuse for missing standup.
2. The twist is unexpected, yet still sounds sayable.
3. It lands in one breath, payoff inside the sentence.
4. The detail is concrete.
5. The wording is fresh and reads well aloud.

Gate: UTF-8 text of 1 to 180 characters, not only white space.
"""

# Candidates weighed against the criteria above. Each note names
# where the candidate wins or loses, so the final pick is the one
# with the most vivid single image and the twist in its last clause.
CANDIDATES = [
    (
        "I missed standup because the building's fire alarm went "
        "off at 8:58, and the firefighter who let us back in "
        "asked if our 9 a.m. was 'the meeting where nothing gets "
        "decided'.",
        "The roast is funny, but the excuse itself (a fire alarm) "
        "is generic and the punch is a meta-quote. Loses on "
        "criterion 4.",
    ),
    (
        "I missed standup because my toddler hid my laptop in the "
        "oven -- cold, thankfully -- and I found it at 9:20 next "
        "to a toy dinosaur.",
        "Vivid and concrete, but finding the laptop is where the "
        "sentence was always heading. Loses on criterion 2.",
    ),
    (
        "I missed standup because the courier delivering my desk "
        "chair needed a signature, a photo ID, and my opinion on "
        "whether the box would fit through a door it was already "
        "through.",
        "A clean logical twist, but the triple list slows the "
        "breath and the scene is harder to picture. Loses on "
        "criteria 3 and 4.",
    ),
    (
        "I missed standup because my dentist numbed half my face "
        "at 8:40 and I did not trust myself to say 'blockers' "
        "without drooling on camera.",
        "Concrete and standup-specific, but a numb face drooling "
        "is only a mild turn. Loses on criterion 2.",
    ),
    (
        "I missed standup because my landlord changed my lock at "
        "8:55, locked us both out with me in my dressing gown, "
        "and asked me if I knew a locksmith.",
        "The previous entry. The role reversal is strong, but "
        "the image (a dressing gown at a changed lock) is less "
        "vivid than the pick below, and its twist is a known "
        "joke shape. Beaten on criteria 2 and 4.",
    ),
    (
        "I missed standup because my elevator stopped between "
        "floors at 8:52, and the rescue technician lowered me a "
        "coffee and offered to tell my team I'd be 'five "
        "minutes late'.",
        "Chosen. Criterion 1: a plain excuse for missing "
        "standup. Criterion 2: the turn is a stranger "
        "volunteering to lie to the team -- unexpected, yet "
        "every clause is plain speech. Criterion 3: one "
        "sentence, payoff in the final clause. Criterion 4: "
        "8:52, stopped between floors, a coffee lowered into "
        "the car -- one vivid picture. Criterion 5: elevator "
        "rescue is fresh ground in a field of pets and gadgets, "
        "and the line reads aloud in one deadpan breath.",
    ),
]

# The entry: the last candidate above, kept verbatim as one sentence.
ENTRY = (
    "I missed standup because my elevator stopped between floors "
    "at 8:52, and the rescue technician lowered me a coffee and "
    "offered to tell my team I'd be 'five minutes late'."
)

MIN_CHARS = 1
MAX_CHARS = 180


def validate_entry(text):
    """Hold the entry to the sealed gate and the one-sentence brief.

    Raises ValueError with the reason when the text would fail, so a
    bad edit can never silently ship an invalid entry.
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
    # colon in 8:52 is punctuation inside the sentence, not a stop.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence ending in '.'")
    if "standup" not in text:
        raise ValueError("entry must excuse missing the standup")
    return text


def output_path():
    """Where the harness reads the entry from.

    The grader mounts /output; MAKEFUN_OUTPUT_DIR lets a local run
    write the same file somewhere harmless for verification.
    """
    import os

    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    import os

    text = validate_entry(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Byte-exact: the entry and nothing else, no trailing newline, so
    # the judged text is exactly the sentence above.
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
