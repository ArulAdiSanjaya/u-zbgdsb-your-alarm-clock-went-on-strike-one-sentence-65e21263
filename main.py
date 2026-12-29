#!/usr/bin/env python3
"""Write the striking alarm clock's one-sentence excuse to entry.txt.

Stdlib only, no network, deterministic: the same line every run.
Three clock times tell the whole story — the 6:15 alarm punched into
snooze, 6:24 renamed "five more minutes", and the 7:40 lie told to
the boss — so the clock's grievance needs no extra setup, and the
punch word "alibi" closes it: the clock is done being the excuse.
"""

import os

LINE = (
    'I went on strike after you punched my snooze button at 6:15, '
    'called 6:24 "five more minutes," and told your boss at 7:40 '
    '"my alarm never went off," and I am done being your alibi.'
)


def validate(line: str) -> None:
    """Guard the brief: one sentence, 1-280 chars, clock's own voice."""
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 280, f"entry is {len(line)} chars, limit is 280"
    assert line.strip() == line and line, "entry must be non-empty, no edge spaces"
    assert not (line[0] in "\"'" and line[-1] in "\"'"), "no wrapping quotes"
    # Exactly one sentence: one terminal period, at the very end, and
    # no other sentence-ending punctuation hiding in quotes or times.
    assert line.endswith("."), "the sentence must end with a period"
    assert line.count(".") == 1, "exactly one period — one sentence only"
    assert "!" not in line and "?" not in line, "no extra sentence feel"
    # The clock speaks for itself and names the strike up front.
    assert line.startswith("I went on strike"), "alarm clock, first person, on strike"
    assert "my snooze button" in line, "the physical grievance must stay"
    # The escalating timeline is the specificity: alarm, snooze, lie.
    for stamp in ("6:15", "6:24", "7:40"):
        assert stamp in line, f"keep the {stamp} timestamp"
    assert (
        line.index("6:15") < line.index("6:24") < line.index("7:40")
    ), "times must escalate in order"
    assert '"five more minutes,"' in line, "keep the snooze renaming"
    assert '"my alarm never went off,"' in line, "keep the lie to the boss"
    assert "your boss" in line, "the lie needs its witness"
    # Punch word closes the line; nothing after it dilutes the joke.
    assert line.endswith("done being your alibi."), "punch word must close the line"
    assert line.count("alibi") == 1, "one alibi, landed once at the end"
    # Each timestamp appears exactly once: a repeated time would blur
    # which moment is the alarm, the snooze, and the lie.
    for stamp in ("6:15", "6:24", "7:40"):
        assert line.count(stamp) == 1, f"{stamp} must appear exactly once"
    # Both quoted phrases are balanced, and the lie is quoted after
    # the snooze renaming, never before it.
    assert line.count('"') == 4, "two quoted phrases, quotes balanced"
    assert line.index('"five more minutes,"') < line.index(
        '"my alarm never went off,"'
    ), "snooze renaming before the lie, in that order"
    assert "  " not in line, "clean single sentence, no double spaces"
    # Economy is scored, so lock the revised length: any future
    # padding has to argue with this assert.
    assert len(line) == 179, "revised line is 179 chars, keep it that tight"


def main() -> None:
    validate(LINE)

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    print(LINE)


if __name__ == "__main__":
    main()
