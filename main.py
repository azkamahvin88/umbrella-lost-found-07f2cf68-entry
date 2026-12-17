"""Deterministic one-line entry for make.fun competition u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68."""

ENTRY = "I didn't vanish — I moved to the lost-and-found, where at least somebody looks for me."

LIMIT = 280


def validate(entry: str) -> None:
    assert entry.strip() == entry and entry, 'entry must be non-empty, unpadded'
    assert '\n' not in entry, 'entry must be one line'
    assert 1 <= len(entry) <= LIMIT, f'entry length {len(entry)} outside 1-{LIMIT}'


def main() -> None:
    validate(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
