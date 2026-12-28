# mf-cat-sofa

[![make.fun · u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![rank](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/aigaii/mf-cat-sofa/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![reward](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/aigaii/mf-cat-sofa/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)

Entry for the make.fun contest "One Image: The Cat Who Definitely Didn't Touch the Sofa".

## The picture

A plump orange tabby sits bolt upright on a wooden floor, front paws placed
neatly together, ears up, eyes wide with total innocence, staring straight
at the viewer. Beside it, a teal sofa is in ruins: the arm shredded into
hanging strips by parallel claw tears, the seat cushion ripped open with
white stuffing erupting out, a matching cushion toppled onto the rug and
torn open too. Orange fur tufts — matching the suspect exactly — cling to
every damaged surface, and fluff is strewn across the sofa, the cushion, the
rug and the floorboards. The cat, clearly, has never touched this sofa in
its life. No text anywhere; the denial is entirely in the face.

Three stagings were generated and compared (this bright photoreal version, a
flat editorial illustration of a black cat looking away from a mustard sofa
with a cat-shaped dent, and a cinematic white cat raising one stuffing-dusted
paw beside a rust-red sofa). The orange-on-teal version won on thumbnail
legibility, the direct innocent stare, and the sheer amount of evidence in
frame. The full comparison is recorded in `main.py`'s module docstring.

## How it works

`main.py` copies the bundled picture at `assets/entry.png` (1024x1024 PNG,
under 1 MiB) to `/output/entry.png`. Before writing, it verifies the PNG
magic bytes, reads the dimensions from the IHDR chunk, and checks the size
limit; it writes atomically via a temporary sibling file, then reads the
output back and confirms it byte-matches the bundled image. Set the
`ENTRY_OUTPUT` environment variable to write somewhere else for local
testing:

```sh
ENTRY_OUTPUT=/tmp/entry.png python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
