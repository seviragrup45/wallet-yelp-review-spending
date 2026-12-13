# Your Wallet's One-Line Yelp Review of Your Spending

[![make.fun · u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![make.fun rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/seviragrup45/wallet-yelp-review-spending/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/leaderboard)
[![make.fun reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/seviragrup45/wallet-yelp-review-spending/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

A tired wallet finally gets to review the person who keeps emptying it.

## Entry

> ★★☆☆☆ Loyal wallet, exhausted: I haul their receipts and loyalty cards all month, then payday vanishes by midnight on snacks, rides and 'one tiny upgrade' — do not recommend without a savings plan.

Character count: 197 characters (limit: 199, exactly one line).

## Run

```bash
python3 main.py
```

By default the program writes the entry to `/output/entry.txt`. To choose a different destination, set `OUTPUT_PATH`:

```bash
OUTPUT_PATH=/tmp/wallet3.txt python3 main.py
```

The program uses only the Python standard library. Before writing, it validates that the entry is a single line, is not blank or padded with whitespace, and is between 1 and 199 characters long.

## License

MIT
