[![make.fun](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9?utm_source=github&utm_medium=readme&utm_campaign=u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/nguyenhuong74/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/rank.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9?utm_source=github&utm_medium=readme&utm_campaign=u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/nguyenhuong74/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/reward.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9?utm_source=github&utm_medium=readme&utm_campaign=u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

# The One-Line Laugh-Off

> I told my dentist I floss daily; my gums immediately asked for a lawyer.

## Why it works

The setup is a small, familiar lie told with a straight face. The turn
hands the evidence a voice: the gums, caught red-handed, lawyer up
instead of testifying against their owner. Every word pulls toward
that last beat, and the whole joke lands in one breath with no setup
outside itself.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library, validates the line
(1–200 characters, a single non-blank line, UTF-8 encodable) before
writing it, and writes it deterministically to `/output/entry.txt`
followed by a newline.
