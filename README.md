[![make.fun](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)](https://make.fun/competitions/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/janiyabautista613/cutest-dog-picture/rank.svg)](https://make.fun/competitions/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/janiyabautista613/cutest-dog-picture/reward.svg)](https://make.fun/competitions/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

# Cutest Dog Picture Showdown

A single AI-generated cute dog portrait, submitted as `entry.png`.

## The picture

A fluffy golden retriever puppy fills the frame, head tilted with huge
soulful amber eyes looking straight at the camera, a tiny happy smile
with the tip of its pink tongue peeking out, and a small hand-knitted
mustard-yellow scarf around its neck. Warm golden-hour light, a clean
warm-cream background, and a few softly blurred autumn leaves drifting
in the bokeh — one clear subject, intentional portrait framing, nothing
distracting. The scarf + falling-leaves autumn setting is the fresh
idea: cosy, seasonal, and charming rather than a stock cute-dog shot.
No caption or text; the picture stands on its own.

## Files

- `main.py` — stdlib-only program. It resolves `dog.png` via `__file__`
  and copies it byte-for-byte to the output directory as `entry.png`.
  The output directory prefers `MAKEFUN_OUTPUT_DIR`, then `OUTPUT_DIR`,
  then `/output`.
- `dog.png` — the AI-generated portrait (binary file, 960x960,
  975,329 bytes — under the 1 MiB / 1024x1024 gate limits).

## Run

```sh
python3 main.py
# or, as the grader does:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
