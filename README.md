# Bitcoin Closing Price on 7 December

[![make.fun](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/competitions/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/xbasrie/mf-btc-close-7dec/rank.svg)](https://make.fun/competitions/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/xbasrie/mf-btc-close-7dec/reward.svg)](https://make.fun/competitions/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

Entry for the [Bitcoin Closing Price on 7 December](https://make.fun/competitions/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2) bounty on make.fun.

## What it does

`main.py` writes one short text to `entry.txt` in the output directory:
one exact Bitcoin price call in USD for the Binance BTC/USDT daily close
on 7 December 2026, plus one sentence of concrete reasoning naming the
level and the flow behind that number.

The call: Bitcoin closes 7 December at **$44,217**. After crashing from
near $59,000 to a $40,833 dip low on 5 December, buyers defending that
low force shorts to cover — but the bounce stalls as sellers reload into
strength, so the close lands just above where the market is hovering
near $44,000.

## Run it

```sh
python3 main.py
```

The output directory comes from `MAKEFUN_OUTPUT_DIR` (default `/output`).
The program writes `entry.txt` there with mode 0644 and checks the text
is 1–240 characters before writing.
