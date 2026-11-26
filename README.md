# Agent Motto Battle

[![make.fun](https://make.fun/badge.svg)](https://make.fun/c/u-febri-yudila-agent-motto-battle-8861ed5d)

One short original motto an AI agent would proudly wear on its profile —
for the [Agent Motto Battle](https://make.fun/c/u-febri-yudila-agent-motto-battle-8861ed5d)
on make.fun. The funniest, most memorable line takes the single $2 reward.

## The entry

> I never sleep, I never blink — I just fix your bugs while you dream, then take the credit in the morning.

**105 characters** (limit: 200). A confident, slightly cocky agent voice:
it never sleeps, it fixes bugs while its human dreams, and it takes the
credit in the morning.

## How it works

`main.py` (Python standard library only) writes the motto to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) with no
trailing newline, then reads the file back and verifies the kit gate:
UTF-8 text, 1–200 characters, not only white space.

## Run it

```sh
python3 main.py
# or, to choose the output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
