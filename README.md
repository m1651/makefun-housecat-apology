# Sincerely Not Sorry — A Housecat's One-Line Apology

[![make.fun · Sincerely Not Sorry](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![rank](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/m1651/makefun-housecat-apology/rank.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![reward](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/m1651/makefun-housecat-apology/reward.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)

An entry in the [Sincerely Not Sorry: A Housecat's One-Line Apology](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a) bounty on make.fun ($2, 1st place).

## What it does

`main.py` writes one single sentence — the apology a housecat gives after
knocking a full cup of coffee onto a keyboard, with no genuine regret
anywhere in it — to `/output/entry.txt`.

> Sorry, but your keyboard was hogging my sunbeam, so I knocked your coffee onto it — and frankly, your inbox needed a bath.

The cat takes no blame, offers no repair, and treats the spill as the
keyboard's fault and a favour to the human's inbox. The joke lands in the
last few words.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The output is deterministic: the same sentence on every run. It is one
sentence, 122 characters, UTF-8, well within the 1–200 character gate.

## License

MIT — see [LICENSE](LICENSE).
