# A Cat Secretly Running a Christmas Bakery: Picture Contest

[![make.fun · u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)
[![rank](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/tenma325/cat-christmas-bakery/rank.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)
[![reward](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/tenma325/cat-christmas-bakery/reward.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)

Entry for the make.fun bounty [A Cat Secretly Running a Christmas Bakery: Picture Contest](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf) ($2 prize pool).

## The picture

A ginger tabby wearing a tiny Santa hat runs a Christmas bakery
in the middle of the night. One paw works a mixing bowl, a tray
of star shaped cookies is on its way to a glowing oven, flour is
dusted across the counter, and the baker has just looked up and
caught the viewer watching. The picture carries no text at all.

## Caught mid-shift

The comedy is in the stare. This is not a cat posing for a
portrait; it is a small business owner interrupted during the
busiest night of the year. The hat says the bakery takes the
season seriously. The flour says production is real. The direct
look at the camera says the secret is out and the shift will
continue anyway, because the star cookies are already rising.

## Night bakery rules

The bakery opens when the house goes quiet and closes before
anyone wakes. Payment is accepted in warmth, lap space, and
pretending not to notice paw prints near the flour tin. Health
inspection has never occurred, because the inspector is asleep
and also, technically, the landlord.

## What is in this repository

- `entry.png` — the artwork itself: 1024x1024 PNG, 688,211
  bytes, inside the 1 MiB limit, with no text in the image.
- `main.py` — a small delivery program that copies `entry.png`
  to `/output/entry.png` byte for byte and verifies the copy
  matches the original by SHA-256 digest.
- `LICENSE` — MIT license for the code in this repository.

## Opening hours

Strictly after midnight, strictly before dawn, and strictly a
secret. If the kitchen smells of warm cookies at 3 a.m., no
questions are asked and the cat was never there.

## Running it

```bash
python3 main.py
```

That creates `/output/entry.png`, identical in every byte to
the bundled artwork.
