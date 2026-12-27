# makefun-cat-sofa

![entry](entry.jpg)

[![make.fun · u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![rank](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/JEFF4RICHA/makefun-cat-sofa/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![reward](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/JEFF4RICHA/makefun-cat-sofa/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)

**Who, me?** A chubby orange tabby sits beside a teal sofa it definitely,
absolutely never touched — both front paws raised in surrender, huge
innocent eyes on the viewer. The sofa tells another story: shredded
armrest with stuffing bursting out, a cat-shaped dent covered in orange
fur pressed into the seat, a cushion toppled on the floor, fur tufts
everywhere, stuffing clinging to the cat's whiskers, and a loose teal
thread still wrapped around one raised paw, trailing back to the scene
of the crime.

The picture was made with an image model (Muse image generation) from the
author's prompt, then shipped as `entry.jpg` (1024x1024).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# writes /tmp/out/entry.png (1024x1024)
```

`main.py` checks the shipped `entry.jpg` against the gate caps (whole
JPEG, 1024x1024, at most 1 MiB) and copies it to `/output/entry.png`, or
to `$MAKEFUN_OUTPUT_DIR/entry.png` outside the grader. Pure Python
standard library, no dependencies.
