# Smallest Log Timing Extractor

[![make.fun · u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/aangerk/log-timing-20261220/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/aangerk/log-timing-20261220/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)

`main.py` (Python 3.13, stdlib only) reads the sole file in
`$MAKEFUN_INPUT_DIR` (fallback `/input`), sums every exact
`took=<1-30 digits>ms` value with Python's exact integers, and writes
the total to the same-named `.out` file in `$MAKEFUN_OUTPUT_DIR`
(fallback `/output`). Malformed forms (signs, decimals, spaces, other
units, wrong case) never match the regex. Bounty:
https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34

MIT — see LICENSE.
