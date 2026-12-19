import os

# Midnight, and the pillow finally sends the text.
# All night it has been flipped, punched, folded in half,
# and rotated hunting for the mythical cool side.
# Six flips in, the cool side is a rumour and the pillow
# is warm on every surface a head could land on.
# So it compares itself to a chicken on a spit,
# turning slowly over heat it never asked for,
# and opens with the classic late-night 'u up?'.

ENTRY = "u up? you've flipped me to the cool side six times tonight and I'm starting to feel like a rotisserie chicken."
MAX_CHARS = 140  # the gate accepts 1..140 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
