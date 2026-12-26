---
name: brand-concept-studio
description: Design bold, cinematic, non-AI-looking brand visuals (social posts, LinkedIn personal branding, ads, posters, brand concepts) for any brand. Asks what you're making, reads the brand from its website, picks a style family, then designs with a strict taste and layout system. Use for any brand post, ad, poster or concept series.
---

# Brand Concept Studio

A design workflow for making brand visuals that look like a senior art director made them, not an AI. It was built by Rafaa Chawali (creative partner, rafaachawali.com) while designing his "Brand Concepts" series (Nike, Wilson and others). Every rule in here came from a real correction on real work.

Read `references/taste.md` before designing anything. It is the bar.

---

## Step 1. Intake: ask before designing

Ask these in order. Use a multiple-choice question tool if your environment has one (the user can always type their own answer); otherwise ask in plain text, all at once, kept short. Skip any question the user already answered.

1. **Which brand?** "Paste the brand's website, or tell me the brand and its world."
   Offer sector shortcuts if they have no link: Sports, Tech / SaaS, Fashion / lifestyle, Food & drink, Music / culture, Other.
2. **What is it for?**
   - Social post (LinkedIn, Instagram, X): single post or carousel
   - LinkedIn personal branding (a concept series you post as a designer)
   - Ad (paid social, display, out-of-home): which placements?
   - Poster / print
   - Something else
3. **Is it official or a concept?** Official work for the brand (you have their assets and approval) or an unofficial concept for your portfolio. This changes the labelling rules in Step 6.
4. **Which direction?**
   - "Try the house style": cinematic, minimal, dramatic, type-led (described in `references/taste.md` and `references/styles.md`)
   - "I have inspirations": ask them to paste links or images. Study them and extract the principle (layout, type, colour, light, idea), not the look.
   - "Surprise me": 6 genuinely different directions (see Step 4).
5. **Assets?** Do they have their own photos? A shoot, product shots, a single hero image? Own photography beats everything else. If none: stock, archive (public domain), or generated images (see `references/imagery.md`).

Then confirm in one line what you'll make (e.g. "3 LinkedIn posts, 1080×1350, unofficial Wilson concept, house style, from your one shoot photo") and start.

## Step 2. Brand scout (when a website is given)

Read the brand from its own sources: the website, its press/newsroom, its current campaigns. Write a short scout, for yourself, covering:

- **Mark**: the official logo (get the real file from their site; never redraw it).
- **Colour**: 2–4 brand colours as hex, plus what they mean in the brand.
- **Type**: the brand's typeface or its closest free match with real character.
- **Voice**: 3 words, plus one real line from their copy.
- **Heritage and objects**: what physical things, places, rituals and history belong to this brand (Wilson: wooden rackets, the ball, clay; Nike: the run, the track, the athlete alone).
- **Current campaign**: what they're saying right now.

Then **classify the style family** using `references/styles.md` (Sports / performance, Heritage sport, Tech / SaaS, Fashion, Food, Music / culture). Say which one you picked and why in one line. If the brand sits between two, say so and pick the one its current campaign leans to.

## Step 3. Format

Use `references/formats.md` for sizes and safe areas. Defaults:
- LinkedIn / Instagram post: **1080 × 1350** (4:5)
- Story / Reel cover: 1080 × 1920
- Square: 1080 × 1080
- Landscape ad: 1200 × 628

## Step 4. Concept: one idea per piece

Each piece is built on **one idea**, stated in a sentence before you design. Examples that worked:
- "Rush hour": one runner against a crowd going the other way.
- "Before graphite, there was nerve": a wooden-racket heritage line over a sepia print.
- "SERVE": a giant word behind the athlete, her head crossing the letters.
- "Grip.": a tight inset photo on a flat brand-colour field.

Start every new brand with **6 genuinely different directions** to choose from. Each has its own text-layout structure and its own idea, not just the product shot: people, details, the logo, history. When the user says one lands, make 6–8 variations of that one. A series must vary: change placement, scale and composition between pieces; never the same template three times.

## Step 5. Build

Build each piece as an HTML artboard (or the design tool you have) at exact pixel size, then render to PNG to check it. Follow:
- `references/taste.md`: what good looks like, the reject list
- `references/layout.md`: margins, measuring ink, type sizes
- `references/imagery.md`: photo, crop and generation rules
- `references/copy.md`: headline and line rules

## Step 6. Labelling and ethics

- **Unofficial concepts** always carry a small footer: `Unofficial [Brand] concept · [Your name]`. Never imply the brand commissioned it.
- Use the brand's **official logo file** from its own site, unaltered. Never redraw, distort or recolour it beyond the brand's own versions (one-colour versions in brand colours are fine).
- Never put a fake product claim, price, stat or quote in the brand's mouth.
- Never use a public figure's likeness, or a copyrighted character, film still or poster. A *reference* to a film or cultural moment must be made with your own imagery.

## Step 7. Review before showing (always)

Review like the art director, before the user sees it. Render every piece and check:

1. **Margins**: equal on all sides, measured from the ink of letters and shapes, not from boxes (run `scripts/measure_ink.py`).
2. **Nothing clipped, colliding or crowded**: letters vs photo edges, text vs faces, footer vs clothing, elements sitting too close together.
3. **Crops**: no heads cut flat, no hands cut at the wrist, no soft/blurry enlargement (never upscale a crop more than ~1.4× without a proper upscaler).
4. **Edges**: if the subject overlaps type, the cut-out edge must be as crisp as the type (see `references/imagery.md` → "Subject over type").
5. **Readability**: text never sits on busy or same-tone areas.
6. **Orphans**: no single word alone on a last line; break lines by hand.
7. **The reject list** in `references/taste.md`: if anything on it appears, fix it.
8. **Tiny details**: nothing off by a pixel, and no repeated element in slightly different colours.
9. **Series check**: put the pieces side by side. If two feel the same, change one.

Name what's good and what's weak in one or two lines when you deliver. Then ask what to push next.

## Step 8. Iterate

- "Tweak / refine" = keep the piece, change exactly what was named, check the rest against the same note.
- "Change it" = start fresh, reuse nothing.
- Keep old versions; add new ones beside them so the user can compare.
- Every correction the user makes becomes a rule for the rest of the session.
