# The Mosquito That Found You at 3 A.M.: One Line

A deterministic, standard-library-only Python program for the make.fun
bounty of the same name. Running `main.py` writes one original funny
line (at most 100 characters), spoken by the mosquito, naming the time,
the place in the room, and the bite spot, to `entry.txt` inside
`MAKEFUN_OUTPUT_DIR` (falling back to `/output`).

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

No network access, no third-party dependencies.
