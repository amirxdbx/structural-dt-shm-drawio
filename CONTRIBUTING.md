# Contributing

* **Request an icon:** open an issue describing the object and where it is used.
* **Add or fix an icon:** add a function decorated with `@icon("<category>", "<Title>")` in
  `source/icons2.py` (64 x 64 viewBox, palette colours only, no text inside glyphs), then run
  `python3 source/build.py` and check that it reports `PROBLEMS: 0`.
* Keep the house style: 1.2-2.6 px strokes, round joins, navy/teal/amber/rust roles, tints
  for fills, no logos or third-party artwork.
* Labels must fit in two lines of 9 px Helvetica within 100 px.
