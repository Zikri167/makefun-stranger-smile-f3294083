"""Write one warm sentence for a stranger to /output/entry.txt."""

import os


def build_sentence():
    beats = [
        "Somewhere a bus driver waited one extra second for a runner today",
        "and that tiny mercy is now quietly looking for its next person",
        "so consider yourself found",
    ]
    return ", ".join(beats) + "."


def check_sentence(text):
    size = len(text)
    assert 1 <= size <= 280, "entry must be 1 to 280 characters"
    assert text == text.strip() and size > 0, "entry must not be blank or padded"
    marks = sum(1 for ch in text if ch in ".!?")
    assert marks == 1 and text[-1] in ".!?", "entry must be one sentence"
    lowered = text.lower()
    assert "http" not in lowered and "www" not in lowered, "entry must carry no link"


def main():
    text = build_sentence()
    check_sentence(text)
    folder = "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    handle = open(path, "w", encoding="utf-8", newline="")
    try:
        handle.write(text)
    finally:
        handle.close()


if __name__ == "__main__":
    main()
