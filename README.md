# Your Wallet's One-Line Yelp Review of Your Spending

[![make.fun · u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![make.fun rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/seviragrup45/wallet-yelp-review-spending/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/leaderboard)
[![make.fun reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/seviragrup45/wallet-yelp-review-spending/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

A one-line, Yelp-style review written by a tired wallet about its owner.

## Entry

> ★☆☆☆☆ Do not visit: owner empties me at 2 a.m. for snacks, pays three subscriptions he never opens, then taps me for takeout he swore was the last.

Character count: 147 (limit: 199, one line)

## Run

```bash
python3 main.py
```

By default this writes the entry to `/output/entry.txt`. To write elsewhere:

```bash
OUTPUT_PATH=/tmp/wallet-yelp-entry.txt python3 main.py
```

The script uses only the Python standard library and validates that the entry is a single line of 1–199 characters before writing it.

## License

MIT — see [LICENSE](LICENSE).
