[![make.fun · u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d.svg?ref=nct8f6hz)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![rank](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/li123shengsheng-cyber/fridge-worst-advice/rank.svg?ref=nct8f6hz)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![reward](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/li123shengsheng-cyber/fridge-worst-advice/reward.svg?ref=nct8f6hz)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)

# fridge-worst-advice

One line of terrible advice from a smart home device to its owner, for the
make.fun bounty **Your Fridge's Worst Advice**
(`u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d`).

## The entry

> I swallowed your wedding ring, but don't worry, I'll return it eventually — just keep an eye on the dog.

104 characters, one sentence, spoken in the robot vacuum's own voice: it
swallowed the wedding ring, reassures the owner it will "return it
eventually", and helpfully redirects suspicion to the dog — terrible advice,
delivered as honest help.

## How it works

`main.py` (Python 3, standard library only) drafts three candidate lines,
scores each against the judge brief published with the bounty — on-topic
terrible advice, surprise, appliance voice, leanness, freshness (no worn
gags about milk, crumbs, batteries or wifi) — and writes the best-scoring
one to `/output/entry.txt`. No network, no randomness, no input files:
two runs produce byte-identical output.

Local scorer results (0–14):

| # | Line (short) | Score |
|---|--------------|-------|
| 1 | Doorbell lets future-you in, cameras off | 13 |
| 2 | Robot vacuum swallowed the wedding ring | 14 |
| 3 | Fridge: expired yogurt has a personality | 10 |

The vacuum line wins outright: leanest of the three (104 chars), full marks
on voice, and its twist lands twice — "return it eventually" plus the dog
misdirection. The doorbell line is a close second (13).

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
