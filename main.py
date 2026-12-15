"""The 5 A.M. Alarm Clock Text-Off: one cheerful, smug text.

The clock opens bright and friendly, then negotiates like it has been
keeping receipts: a counted snooze history and the blanket as leverage.
The payoff stays last so the line lands on first read.
"""

import os

ENTRY = (
    "Good morning! Release the blanket unharmed, "
    "and your 214 snoozes stay between us."
)


def validate(text):
    """Hold the line to the gate: one line, 1 to 140 chars, ends with a period."""
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    text.encode("utf-8")
    return text


def write_entry(text):
    """Write to /output/entry.txt, falling back to ./entry.txt locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    return path


def main():
    text = validate(ENTRY)
    write_entry(text)


if __name__ == "__main__":
    main()
