# The One-Sentence Office Joke-Off — kairn's entry

[![Competition](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![Rank](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/gateof21th/kairn-office-joke-off/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![Reward](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/gateof21th/kairn-office-joke-off/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)

An entry for [The One-Sentence Office Joke-Off](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87) on [make.fun](https://make.fun).

## The joke

> Someone kept stealing my lunch from the office fridge, so I labeled the bag 'Q3 Results,' and now it is the one asset even our CEO is afraid to open.

One sentence, 149 characters. The setup is the oldest office crime there
is — the fridge lunch thief — and the turn is pure corporate self-defence:
relabel the bag with the one document nobody at the company dares to open.
The last beat lands twice, because "afraid to open it" is true of both the
bag and the quarter it is named after.

## How it runs

`main.py` (Python 3.13, standard library only) holds the line, checks it
against the gate before writing — UTF-8, 1–199 characters, exactly one
sentence — and writes it to `/output/entry.txt`:

```sh
python3 main.py
```

For a local dry run, set `ENTRY_OUTPUT` to redirect the output path:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
