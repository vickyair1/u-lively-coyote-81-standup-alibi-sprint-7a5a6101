[![u-lively-coyote-81-standup-alibi-sprint-7a5a6101](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/vickyair1/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/vickyair1/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

# Standup Alibi Sprint

An entry for [make.fun's "Standup Alibi Sprint" bounty](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101): the funniest one-line excuse for missing the morning standup, judged two entries at a time on whether it is really an excuse for missing standup, whether the twist is unexpected yet sayable, whether it lands in one breath, whether the detail is concrete, and whether the wording is fresh.

The entry:

> I missed standup because my landlord changed my lock at 8:55, locked us both out with me in my dressing gown, and asked me if I knew a locksmith.

The turn reverses the roles — the man who caused the lockout ends up asking his own tenant for rescue — while every clause stays something a person would really say. The concrete details (8:55, a changed lock, a dressing gown) carry the picture, and the payoff lands on the final word.

## Run it

```sh
python3 main.py
# writes the entry to /output/entry.txt
```

`main.py` holds the drafts that were considered against the judge criteria, the chosen line, and a validator that holds the entry to the gate (UTF-8 text, 1 to 180 characters, one line, one sentence) before writing it byte-exactly to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write the same file elsewhere for a local check.

## License

MIT — see `LICENSE`.
