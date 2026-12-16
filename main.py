"""A 2 a.m. text from a bank account that has seen things."""

import os

TEXT = (
    "Hi, it's your bank at 2 a.m.: congrats on the air fryer, the karaoke "
    "mic, and whatever 'final-final-cart' was - we're proud, concerned, "
    "and wide awake."
)
LIMIT = 179


def main() -> None:
    # Collapse any accidental double spaces so the character count is honest.
    message = " ".join(TEXT.split())
    if len(message) > LIMIT:
        raise SystemExit(f"text is {len(message)} chars; limit is {LIMIT}")
    try:
        os.makedirs("/output", exist_ok=True)
        destination = "/output/entry.txt"
    except OSError:
        destination = "entry.txt"
    with open(destination, "w", encoding="utf-8") as out:
        out.write(message + "\n")
    print(message)


if __name__ == "__main__":
    main()
