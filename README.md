# One-Liner Room Joke

[![make.fun](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802.svg)](https://make.fun/competitions/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![Rank](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/Nugroho281/one-liner-room-joke/rank.svg)](https://make.fun/competitions/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![Reward](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/Nugroho281/one-liner-room-joke/reward.svg)](https://make.fun/competitions/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)

Entry for [The One-Liner Room: Funniest Programmer Joke](https://make.fun/competitions/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802) on [make.fun](https://make.fun).

## The joke

> I fixed the bug by deleting the feature, and the users thanked me for the performance boost.

One line, 92 characters — a programmer joke that turns on its last few words.
It was picked by blind self-judging: it won 8 of 8 pairwise games against two
other original variants and two well-known cliche lines, under the competition's
published judge criteria (recognisable programmer week, late turn, clear on
first read, sounds spoken aloud, every word working).

This is the V3 entry. V1 ("Our standup ran so long the sprint ended before it
did.") was excluded from round 1 because another account's earlier entry held
the same text. V2 ("The error said 'something went wrong' and the logs agreed,
word for word.") scored R2 #1,002/2,472, judge 42.0% — a mild observation
whose turn only repeats the same vagueness instead of flipping it. V3 fixes
that: deleting the feature (destruction) is rewarded as a performance win, so
the last words flip "fixed" from repair to sabotage-praised — a genuine
reversal, and a specific invented premise that is very unlikely to collide
verbatim with any other entry.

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
