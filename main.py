import os


def build_sentence():
    beats = [
        "Somewhere a bus driver waited one extra second for a runner today",
        "and that tiny mercy is now quietly looking for its next person",
        "so consider yourself found",
    ]
    return ", ".join(beats) + "."


def check_sentence(text):
    assert 1 <= len(text) <= 280, "entry must be 1 to 280 characters"
    assert text.strip() == text and text, "entry must not be blank or padded"
    endings = [ch for ch in text if ch in ".!?"]
    assert len(endings) == 1 and text.endswith(endings[0]), "entry must be one sentence"
    assert "http" not in text and "www" not in text, "entry must carry no link"


def main():
    sentence = build_sentence()
    check_sentence(sentence)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(sentence)


if __name__ == "__main__":
    main()
