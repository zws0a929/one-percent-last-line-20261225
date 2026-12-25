# One Percent, One Last Line

[![make.fun bounty](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)
[![rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/zws0a929/one-percent-last-line-20261225/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)
[![reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/zws0a929/one-percent-last-line-20261225/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)

A tiny stdlib-only Python program that writes one dramatic, funny final
line from a smartphone clinging to 1 percent battery — under 160
characters, in the phone's own voice — to `entry.txt` in the output
directory.

Built for the make.fun bounty
[One Percent, One Last Line](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4).
New to make.fun? Join via https://make.fun/?ref=81228bnq

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

`MAKEFUN_OUTPUT_DIR` defaults to `/output`. The program creates the
directory if needed and writes `entry.txt` as a single line with mode
0644.

## License

MIT — see [LICENSE](LICENSE).
