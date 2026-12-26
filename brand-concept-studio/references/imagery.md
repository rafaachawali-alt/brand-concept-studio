# Imagery rules

## Sources, best to worst
1. The user's own shoot. One great photo used well beats ten average ones.
2. Real stock or archive photography that matches the style (cinematic, minimal, one subject). Check what's actually in the photo before captioning it.
3. Generated images (only with the user's go-ahead, since they cost credits).

If none of these gives you a convincing image, use a simple symbol that carries the meaning rather than a full illustrated scene. Illustrated scenes read as AI.

## Use one photo well
When the user has a strong shoot, stick to **one image** and vary the story through crop, scale, colour treatment and type, not by mixing in weaker photos. Mixing sources is where quality drops.

## Crops
- Crop from the **original full-resolution file**, never from an already-scaled export.
- Don't enlarge more than ~1.3–1.4×; beyond that, use a real upscaler or choose a wider crop. Blurry crops are the first thing a viewer notices.
- Never cut the top of a head flat, or hands/feet at the joints. If the subject needs headroom you don't have, move the type instead.
- Extending a plain backdrop (seamless paper, sky) by mirroring a few rows is acceptable for small headroom shifts; extending anything with detail is not.

## No cut-and-paste
- Don't cut people out and paste them onto new backgrounds: missing shadows, halos and floating feet read as AI instantly.
- Keep the photo's natural shadow, depth and light.

## Subject over type (the "head crossing the letters" effect)
Correct method: the photo is the background, the type sits above it, and a **matte of the same photo, perfectly aligned**, sits on top so only the chosen part of the subject (head, hair, shoulder) covers the letters.
- Only let **solid, simple edges** cross the type: hair silhouette, shoulder, a racket frame. Never fine detail (strings, nets, fingers, flyaway hair). Move the type or the subject until only the clean part overlaps.
- Remove everything from the matte that shouldn't overlap.
- **Harden the matte edge**: automatic background removal leaves a soft, feathered band on hair. Over a sharp flat letter it looks like a sloppy cut-out. Threshold the alpha, choke it ~2px, then smooth it with a ~1px blur, so the subject's edge is as crisp as the type but not jagged. Check at 3× zoom.

## Generating images
- Write prompts as a director: subject, wardrobe, pose, light, lens, backdrop, film stock, mood.
- **Always state: plain clothing and objects with no logos, text, patches, badges, crests or labels.** Some models add them anyway; if one does, regenerate or switch model. Never retouch them out afterwards; the fix shows.
- Keep one model consistent across a series (same face, hair, wardrobe), different poses.
- Draft cheaply, show the user stills, and only then spend on finals.

## Treatments that work
- **Black & white**: high contrast, lifted blacks slightly, grain.
- **Duotone / sepia print**: grayscale → map dark to a deep brown, light to cream; add 3–4% grain.
- **Double exposure**: a second copy, blurred slightly and offset, blended with screen at ~30%.
- **Effect behind the subject**: apply an effect (glitch, echo, colour shift) to the background only, using the aligned matte so the face stays clean on top.
