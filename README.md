# Bitcoin Prediction Price Tomorrow

[![make.fun](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/Hasanrdp/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/rank.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/Hasanrdp/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/reward.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)

Entry for the [Bitcoin Prediction Price Tomorrow](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe) bounty on [make.fun](https://make.fun).

## What it does

`main.py` writes one short Bitcoin price forecast for the close of 6 December 2026 — the day after entries close — to `/output/entry.txt`. The forecast is a fixed, deterministic text: no network, no randomness, no clock reads.

## The forecast

> Bitcoin closes Dec 6 at $54,700. Today's -14% flush to $51,400 washed out leverage after the $59,600 top, and buyers defended $51,000 while funding reset. The bounce retraces 40% of the $8,200 drop, stalling under broken $57,300 support. Wrong if $51,000 breaks — then $48,000.

The call: after the 3 December flush (BTC $51,447, −13.9% in 24h, down from a ~$59,633 close on 2 December), the bounce retraces 40% of the $8,200 drop — $51,400 + $3,280 ≈ $54,700 — and stalls under the broken $57,300 support. The invalidation is named: a break of $51,000 opens $48,000.

## Run it

```sh
python3 main.py
```

The program checks the text against its pinned SHA-256 (`148521e53cb6eedba1a2922ef78b09e9f28602a3dba6eda727e9b69a726bada6`) and exact byte count (279 bytes, 277 characters — inside the 1–280 character gate) before writing, and fails loudly on any mismatch. Two runs write byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
