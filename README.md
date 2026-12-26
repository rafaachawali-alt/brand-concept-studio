# Brand Concept Studio: a Claude skill

A skill that turns Claude into a brand art director: it asks what you're making, reads a brand from its website, picks the right style family, and designs social posts, LinkedIn personal-branding concepts, ads and posters with a strict taste and layout system, so the result looks designed, not AI-generated.

Built by **Rafaa Chawali**, creative partner ([rafaachawali.com](https://rafaachawali.com)), from the rules and corrections behind his *Brand Concepts* series.

## What it does
1. **Intake**: asks for the brand (paste a website or pick a sector), what it's for (social post, LinkedIn branding, ad, poster), official vs. unofficial concept, and direction: the built-in house style or your own inspirations.
2. **Brand scout**: reads the mark, colours, type, voice, heritage and current campaign from the brand's own site.
3. **Style family**: Sports / performance, Heritage sport, Tech / SaaS, Fashion, Food & drink, Music / culture, each with proven layout recipes.
4. **Design**: one idea per piece, 6 different directions to choose from, real margin measuring, crop and imagery rules.
5. **Review**: checks margins, crops, edges, readability and the "AI vibes" reject list before showing you anything.

## Install
- **Claude apps**: zip the `brand-concept-studio/` folder and upload it as a skill in Claude's settings (if your plan supports custom skills; see Anthropic's help center for where).
- **Claude Code**: copy `brand-concept-studio/` into `~/.claude/skills/` (or your project's `.claude/skills/`).

Then just ask: *"Make 3 LinkedIn posts for nike.com"* or *"Design an ad for this brand: [link]"*.

## Structure
```
brand-concept-studio/
  SKILL.md               workflow: intake → scout → format → concept → build → review
  references/
    taste.md             the house style and the reject list
    styles.md            style families and layout recipes
    formats.md           sizes, grids, safe areas
    layout.md            margins measured from ink, balance, type
    imagery.md           crops, no cut-and-paste, subject-over-type, generation rules
    copy.md              headline and line rules
  scripts/measure_ink.py check margins from the rendered pixels
```

## Ethics
Unofficial concepts are always labelled `Unofficial [Brand] concept · Your name`. Use only official logo files, unaltered. No fake claims, no public-figure likenesses, no copyrighted characters or film stills.

## License
MIT. Use it, fork it, make it yours. A credit is appreciated.
