# One Egg, One Legendary Breakfast

[![make.fun · u-mfnakmal-one-egg-one-legendary-breakfast-92906f22](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)
[![rank](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/dewikagura/one-egg-legendary-breakfast/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)
[![reward](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/dewikagura/one-egg-legendary-breakfast/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)

[![make.fun bounty](https://img.shields.io/badge/make.fun-One%20Egg%2C%20One%20Legendary%20Breakfast-orange)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)
[![Reward $2](https://img.shields.io/badge/reward-%242%20%C2%B7%205%20places-green)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)
[![Deadline](https://img.shields.io/badge/deadline-6%20Dec%202026%2023%3A10%20WIB-red)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)

Entry for the make.fun bounty
[One Egg, One Legendary Breakfast](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22):
photograph one legendary breakfast made from a single egg and whatever is
already in the kitchen.

## The dish: the Golden Dome

A dome of egg-fried rice on a cream plate, plate filling the frame, tight
top-down crop. One egg does three jobs, all visible in the picture:

1. **It sauces the rice** — the egg coats every grain, so the whole mound
   is golden and glossy.
2. **It crowns the plate** — a fried egg sits on top of the dome, its yolk
   glossy and runny, a river of yolk running down the dome.
3. **It crisps into lace** — the white's lacy edges become golden chips at
   the base of the dome.

Pantry staples only: rice, spring onion, chilli, sesame. Warm morning
light from the top left, visible steam, no text on the image.

## How it is made

`main.py` renders the plate procedurally in pure Python (stdlib only —
no network, no fetched photos, no AI image generation at runtime) and
writes one 1024×1024 PNG to `/output/entry.png`.

```sh
python3 main.py
```

## Verification

- Two runs write byte-identical output
  (`md5 7d308598aa23b990a655fb61a4433a03`).
- Output: 1024×1024 PNG, 191,122 bytes — inside the 1 MiB gate.
- Runtime: ~3 s per run, inside the 60 s budget.

See [DESIGN.md](DESIGN.md) for the five candidate dishes the mock-judge
panel weighed and why the Golden Dome won.
