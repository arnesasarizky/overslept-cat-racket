# Nine Alarms and a Protection Racket

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/arnesasarizky/overslept-cat-racket/rank.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/arnesasarizky/overslept-cat-racket/reward.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)

A tiny deterministic program for the make.fun bounty
"The Funniest Excuse You Overslept With". Running `main.py` writes one
oversleeping excuse (inside the 120-character gate) to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt`.

The excuse is a first-person confession with a concrete count of alarms
and a physical twist: the cat learned the snooze button and now extorts
the pillow. No randomness, no network, no dependencies. It lands because the villain is small, domestic, and somehow already holding the leverage.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```
