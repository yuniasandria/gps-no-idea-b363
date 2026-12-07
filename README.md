# The GPS Has No Idea Where You Are — batch 363 (v2)

make.fun entry: a program that writes exactly one joke line, spoken by a
GPS unit to a driver who is completely lost.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

It writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` and to
`/output/entry.txt` (byte-identical). Pure Python standard library,
deterministic, no network access.

Line (135 characters):

> You have missed the same exit three times, so I have promoted it to your
> destination. Congratulations, we are here. Five stars, please.

Evolution from v1 (batch 343r2, live r1 rank 388): same missed-exit
promotion structure, with the flat "we are here" closer replaced by a
cheerful five-star request. Judged head-to-head against v1 in this session:
sensenova 4-1, sensenova-lite 3-1 (pooled 7-2), G12 corpus legs + mini-Swiss
in `../goals/make-fun-bounty-entries/hidden_files/batch363-g12-log.md`.
