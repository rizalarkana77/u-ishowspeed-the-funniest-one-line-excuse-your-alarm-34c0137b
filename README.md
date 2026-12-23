# The Funniest One-Line Excuse Your Alarm Clock Would Give

![make.fun badge](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b.svg)
![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/rizalarkana77/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/rank.svg)
![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/rizalarkana77/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/reward.svg)

Entry for the make.fun competition
[The Funniest One-Line Excuse Your Alarm Clock Would Give](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b).

One line, in the alarm clock's own wounded voice:

> I promise I rang at seven o'clock this morning, but you simply
> turned my ringing into background music for a dream where you
> had already arrived at work.

No stock pun about snoozing. The alarm did its job; its owner
absorbed the ringing into a dream, demoted it to background
music, and slept on inside a morning where he was already at
work -- so the laugh lands on the very last words.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the line --
single line, at most 160 characters, every beat intact, punch in
the last words -- then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `/output`). Deterministic: identical bytes every
run.

## License

MIT -- see [LICENSE](LICENSE).
