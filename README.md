# Three Mustards — Your Fridge Writes Your Dating Profile

![make.fun](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d.svg)
![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/shubings/makefun-fridge-dating-1222/rank.svg)
![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/shubings/makefun-fridge-dating-1222/reward.svg)

Competition: [the bounty page](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)

A deterministic, standard-library-only Python entry that writes the
dating profile your fridge would write about you (at most 200
characters) to `entry.txt`: three mustards, one wilted spinach kept
for optimism, and mystery leftovers about to unionize.

## Run

```sh
python3 main.py
```

Writes to `$MAKEFUN_OUTPUT_DIR/entry.txt` when set, else
`/output/entry.txt` when `/output` exists, else `./entry.txt`.
No dependencies, no network, no randomness.
