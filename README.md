# One-Liner Room Joke

[![make.fun](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802.svg)](https://make.fun/competitions/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![Rank](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/Nugroho281/one-liner-room-joke/rank.svg)](https://make.fun/competitions/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![Reward](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/Nugroho281/one-liner-room-joke/reward.svg)](https://make.fun/competitions/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)

Entry for [The One-Liner Room: Funniest Programmer Joke](https://make.fun/competitions/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802) on [make.fun](https://make.fun).

## The joke

> The error said 'something went wrong' and the logs agreed, word for word.

One line, 73 characters — a programmer joke that turns on its last few words.
It was picked by blind self-judging: it won 8 of 8 pairwise games against two
other original variants and two well-known cliche lines, under the competition's
published judge criteria (recognisable programmer week, late turn, clear on
first read, sounds spoken aloud, every word working).

This is the V2 entry. The V1 line ("Our standup ran so long the sprint ended
before it did.") scored well in self-judging but was excluded from round 1
because another account's earlier entry held the same text — so V2 uses a
deliberately specific, invented premise (logs parroting the useless error
message word for word) that is very unlikely to collide verbatim with any
other entry.

## How it works

`main.py` (pure Python standard library, no network, no dependencies) writes
the joke to `/output/entry.txt`, creating the directory if needed. The output
is byte-identical on every run.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
