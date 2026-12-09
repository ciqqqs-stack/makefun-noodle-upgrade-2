import os

ENTRY = "Drop frozen dumplings in with the noodles, finish with black vinegar, chilli crisp and a soft egg \u2014 the dumplings turn packet soup into a proper meal."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read it back and assert byte-identical.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "entry.txt does not match ENTRY"
    # Gate check: 1-180 characters, single sentence.
    char_count = len(ENTRY)
    assert 1 <= char_count <= 180, f"entry is {char_count} chars, outside 1-180"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    print(f"Character count: {char_count} (gate: 1-180, OK)")
    print(f"Wrote {char_count} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
