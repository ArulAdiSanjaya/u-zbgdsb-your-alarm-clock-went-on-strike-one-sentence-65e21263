[![make.fun · u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263](https://make.fun/badge/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263.svg)](https://make.fun/bounty/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263)
[![rank](https://make.fun/badge/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263/ArulAdiSanjaya/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263)
[![reward](https://make.fun/badge/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263/ArulAdiSanjaya/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263)

# Your Alarm Clock Went on Strike — One-Sentence Excuse

An entry for the make.fun bounty
[u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263](https://make.fun/bounty/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263):
exactly one sentence, at most 280 characters, spoken by the alarm clock
itself excusing going on strike this morning and making you late.

The entry text (179 characters):

> I went on strike after you punched my snooze button at 6:15, called 6:24 "five more minutes," and told your boss at 7:40 "my alarm never went off," and I am done being your alibi.

Drafts, ranking against the judge brief, and revision passes are in
[`notes/drafts.md`](notes/drafts.md).

## Run

Stdlib-only Python 3, no network, deterministic:

```sh
python3 main.py
```

It prints the line and writes it to `/output/entry.txt` (falling
back to `output/entry.txt` if `/output` is not writable), asserting
one line, 1–280 characters, no leading/trailing spaces, no quotation
marks wrapping the whole line, exactly one period (one sentence),
the clock's first-person strike, the 6:15 → 6:24 → 7:40 timeline in
order, and that the punch word "alibi" closes it.

## License

MIT — see `LICENSE`.
