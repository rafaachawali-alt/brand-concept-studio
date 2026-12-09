# Layout rules

## Equal margins, measured from ink
Boxes lie. A 300px condensed "W" has side bearings; a text box at left:80px puts the ink at ~84–90px. Always measure where the **pixels** of letters and shapes start and end.

- Every element's ink starts on the same left line (80px on a 1080-wide post).
- **Text column beside a photo**: the gap between the widest line of text ink and the photo edge equals the outer margin (80px). Adjust the photo's left edge or the text size until it does.
- Text inside a frame (card, box, net) has the same spacing to the frame on every side.
- Use `scripts/measure_ink.py` on the rendered PNG and nudge positions (e.g. `left:76px`) until ink sits exactly on the line.

## Balance
- No dead zones: if everything bunches at the top and leaves an empty band above the footer, rebalance (anchor text to the footer, move the image to the middle).
- The heaviest element (the headline or the subject) decides the composition; everything else aligns to it or to the margin.
- Pushing a photo or shape past the frame edge creates scale and energy; do it on purpose, on one side.

## Type
- One family, several weights, beats two families. Contrast comes from weight and size, not from italics.
- Condensed caps headline: line-height ~0.82, tight; check letters don't collide with the photo or subject.
- Break lines by hand to kill orphans (`<br>`): "Hold your nerve.<br>Hold your serve."
- Same text colour across a series.

## Rendering and checking
Build each piece as HTML at its exact size, render with a headless browser (e.g. Playwright) to PNG, and inspect the PNG, at 100% and zoomed in on every edge where text meets image.
