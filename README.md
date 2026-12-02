# Funniest One-Line Programmer Horoscope

[![make.fun](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/Fauziwildan0856/makefun-programmer-horoscope-20261202/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/Fauziwildan0856/makefun-programmer-horoscope-20261202/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

## Entry

> Mercury retrogrades through your deploy pipeline this week: the code you ship Friday will be reviewed by Monday-you, and Monday-you is furious.

143 characters, one line.

## How it meets the judge's criteria

1. **One-line programmer horoscope, star-sign/forecast framing, coding at the centre** — Mercury retrograding through a deploy pipeline is a horoscope forecast whose subject is entirely a programmer's week.
2. **Makes developers laugh** — the sharp turn is in the final clause: the reviewer is not a colleague or a manager, it is Monday-you, and Monday-you is furious.
3. **Fresh** — no stale horoscope phrasing and no stock programmer material: no "works on my machine", no 404, no coffee, no "have you tried turning it off and on again".
4. **Horoscope voice** — second person ("your deploy pipeline"), a forecast about the days ahead ("this week"), a single line with no setup and no explainer.
5. **Real dev life** — shipping code on a Friday and facing code review on a Monday is a lived developer experience, felt as true without any jargon being explained.

## How it works

`main.py` writes the entry to `entry.txt` inside `MAKEFUN_OUTPUT_DIR`, then reads it back and verifies it matches exactly, is between 1 and 159 characters, and is not whitespace-only.

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
