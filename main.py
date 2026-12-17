"""Deterministic one-line entry for make.fun competition u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68.

The umbrella speaks for itself: it never vanished, it moved to the
lost-and-found, the one place where somebody actually looks for it.
Running this module validates that exact line, writes it to
entry.txt (or /output/entry.txt when that directory exists), and
prints it.  No input, no randomness, no dependencies: the output is
byte-identical on every run, which is what a judged one-liner needs.
"""

ENTRY = "I didn't vanish — I moved to the lost-and-found, where at least somebody looks for me."

LIMIT = 280


def validate(entry: str) -> None:
    """Check the umbrella's excuse against every rule of the brief.

    The competition asks for the funniest one-line excuse an umbrella
    could give, in at most 280 characters.  The humour here is a small
    reversal: the umbrella did not vanish, it relocated to the one
    place where somebody actually looks for it.  These checks keep
    that reversal intact — denial first, lost-and-found second, the
    wistful payoff last — and guard the single-line format.
    """
    assert entry.strip() == entry and entry, 'entry must be non-empty, unpadded'
    assert '\n' not in entry, 'entry must be one line'
    assert '\r' not in entry and '\t' not in entry, 'no tabs or carriage returns'
    assert '  ' not in entry, 'entry must not contain double spaces'
    assert 1 <= len(entry) <= LIMIT, f'entry length {len(entry)} outside 1-{LIMIT}'
    assert entry.endswith('.'), 'entry must end with a full stop'
    assert entry.count('—') == 1, 'exactly one em dash carries the reversal'
    words = entry.split()
    assert 10 <= len(words) <= 30, f'word count {len(words)} outside 10-30'
    lowered = entry.lower()
    for beat in ("didn't vanish", 'lost-and-found', 'looks for me'):
        assert beat in lowered, f'missing story beat: {beat}'
    assert lowered.index("didn't vanish") < lowered.index('lost-and-found')
    assert lowered.index('lost-and-found') < lowered.index('looks for me')
    assert entry.startswith("I didn't vanish"), 'must open with the denial'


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
