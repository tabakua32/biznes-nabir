# Logo

Read at steps 5 and 6 of SKILL.md.

## Logo Design

A logo is an **identifier, not an explanation**: a simple, distinctive,
relevant mark that works at 16 px and on a building, in one colour, for decades. Your job is to find one clear idea,
build it with craft, prove it works, and present it so it's judged on the right criteria.

Reply in the user's language. Keep the process visible but light: short explanations, real files, clear choices.

### Pick the mode

| The user wants… | Mode |
|---|---|
| A new logo | **Design** (full or fast track below) |
| Feedback on a logo | **Critique** |
| To modernise/replace a logo | **Redesign** (then the Design phases) |
| Guidelines, sub-brands, patterns, motion | **System** |
| Favicon/app icon/variants from an existing mark | **Assets** |

**Fast track** (user wants results now, or gives little info): ask at most five questions in one message
, or skip questions entirely, state your assumptions, and go straight to three
concepts. You can always iterate after they react.

**Concept checkpoint — show the logos before building anything else.** Every Design and Redesign run pauses after the
concepts are built and tested (Phase 6): show the user the concept overview image, one line per concept and your
recommendation, then *offer* the full logo kit and wait for their answer. Build the kit (Phase 7) only after they pick a
direction and say yes. The kit is most of the work and only makes sense for an approved direction; showing concepts
first lets the user steer cheaply and keeps them in control. Skip the pause only when the user explicitly says not to
check in (e.g. "don't ask, just deliver everything"). If the user can't reply at all, stop at the checkpoint anyway and
describe what the kit would contain.

### Design workflow

#### Phase 1 — Discovery → brief
Learn: name (exact spelling), what they do, audience, 3–5 brand adjectives, competitors, constraints (colours, equity,
where it must work), decision-maker. Write a short brief and list your assumptions. Adjectives are the most valuable input — they become visual cues.

#### Phase 2 — Research & strategy
1. See what the category looks like, so you can avoid blending in (lean on your own knowledge of the category).
2. List the category's **clichés** explicitly (e.g. fintech: blue, upward arrows, shields, globes; coffee: beans,
   steam, cups) — treat them as off-limits unless you give them a genuinely fresh form.
3. **Word map**: name, offering, adjectives, promise → nouns, metaphors,
   opposites; circle the intersections.
4. Choose candidate **mark types** (wordmark, monogram, letterform, pictorial, abstract, emblem, mascot, combination). Explore at least two different types.

#### Phase 3 — Concepts
- Write **8–12 one-sentence concepts** spread across mark types. Each needs an ownable twist; a sentence that could
  describe a competitor's logo is not a concept. (If you can't say it in one sentence, it won't read in a glance.)
- Score them quickly (idea clarity, distinction, simplicity, relevance, small-size strength) and pick the **three
  strongest and most different**. Briefly show the user the longlist only if it helps them steer.
- Before building, make sure you're not recreating an existing mark.
- Keep it lean: one-liners are cheap, builds are expensive. Build only the three; don't polish ideas you'll drop.

#### Phase 4 — Build in SVG (black first)
- Describe the construction in words first (primitives, radii, angles, grid unit), then write the SVG. Canvas `viewBox="0 0 256 256"` for symbols; lockups keep height 256.
- Solid black on white; no colour yet. Few anchors, arcs for circular geometry, exact angles (0/15/30/45/60/90°),
  consistent stroke widths and radii, real holes (`fill-rule="evenodd"`) for negative space.
- No `<text>` in finished marks — construct letterforms as paths. For exploration you may use `<text>` but flag it.
- Save every meaningful iteration (`concept-a-v1.svg`, `-v2.svg`…) instead of overwriting — you'll want to compare.

#### Phase 5 — Test & refine (loop at least twice)

Open and look. Fix what fails, then re-run. Key refinements:
- **Scale**: the idea survives 16–24 px; gaps and strokes big enough; otherwise simplify or add a small-size version.
- **Optical corrections**: overshoot round/pointed forms (~1–3 %), fix the bone effect on rounded shapes, thin
  horizontals slightly, centre optically (slightly above geometric centre), thin the reversed version.
- **Balance**: stable, not accidentally tilted, evenly distributed, consistent weights, near-square symbol footprint.
- **Readings**: mirror, rotate 180°, view tiny — check for unintended shapes or meanings.
- **Distinction**: shelf test against competitors; the familiarity test (if it feels familiar and isn't yours, it's
  someone else's).
- **Craft pass** (where AI-drawn marks usually fall short): (1) *Letter test* — does every modified letter still read
  as the intended letter at first glance? If a K reads as an h, revise. (2) *Junctions* — inspect every place strokes
  meet: no accidental notches, slivers, lumps or ink traps. (3) *Peer test* — put your mark next to 3–4 exemplary
  marks at the same size; it should look equally resolved. (4) *Literalness* — if a concept is simply the product drawn (a cup for coffee),
  push it further or drop it.

#### Phase 6 — Show the concepts, then stop (checkpoint)

View the image yourself, then show it to the user (attach or display the PNG; if you can't share files, give the
path) with the chat format below. Greyscale first — colour triggers taste debates; you may add a small colour hint
for your recommendation. End with the kit offer and **wait for the answer**:

> Want me to prepare the full logo kit for the direction you choose? It includes: the colour palette with one-colour
> and reversed versions, horizontal and stacked lockups, a small-size cut, favicon + app-icon + web-icon set, a
> presentation board with mockups for your industry, and a one-page usage guide.

If they want changes instead, iterate on the concepts (back to Phase 4–5) and show the sheet again.

#### Phase 7 — Build the kit (only after the user says yes)
1. **Refine the chosen direction**: final geometry, optical corrections, small-size cut, thinned reversed version.
2. **Colour**: 1–2 colours ideally, ownable in the category, reproducible (HEX/RGB/CMYK/Pantone), accessible; the
   one-colour and greyscale versions must still work.
3. **Typography & lockups**: type study, custom letters for ownership, optical spacing, max two families; horizontal, stacked, symbol-only, wordmark-only — lock relative sizes and spacing.
4. **Presentation board** with industry-relevant mockups (a café gets cups and bags, a dev tool gets a README and terminal; for the owner's own carriers see carriers.md).
5. **Export the files**: black, white, brand-mono, square, favicon and app-icon SVGs.
6. **Guidelines & handover**: compact guidelines (https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/kartky/DESIGN.md: clear space from a logo
   element, minimum sizes, colour codes, approved backgrounds, misuse), masters (SVG; PDF/AI/EPS if the user has the
   tools), and handover notes (rationale, test results, open items). 

### Principles to hold onto

1. **Who, what, why first** — let the problem dictate the solution; design for where the business is going.
2. **Identify, don't explain** — one signpost, not a catalogue of services.
3. **Simple, but not plain** — reduce until the idea is clear, then make one detail ownable.
4. **Relevant, not literal** — evoke the attitude; don't draw the product. Fresh forms of familiar signs work.
5. **Distinct** — know the category; depart from what blends together.
6. **Memorable** — shape and colour are the first memory hooks; one defining feature.
7. **One idea** — explainable in one sentence; a light puzzle is good, a riddle is not.
8. **Small and large** — 16 px and 16 m; one colour; reversed; embroidered.
9. **Timeless over trendy** — build on a concept, not an effect.
10. **Foundation of a system** — never judge a logo in a void; it must seed patterns, icons, motion.
11. **Craft matters** — geometry, optical corrections, spacing; the invisible details separate good from great.
12. **Be strong, not stubborn** — defend the strategy, stay open on details, and value feedback.

### Red flags — fix before showing anything

- Clip-art literalism (a tooth for a dentist, a house for real estate) or category clichés with no twist.
- Generic initials in an unmodified stock font; default-weight geometric sans with nothing ownable.
- More than three colours without a conceptual reason; gradients or shadows used to rescue a weak form.
- Details smaller than ~1/48 of the mark, hairlines, tight gaps that close at small sizes.
- Near-miss angles, lumpy curves from too many anchors, inconsistent stroke weights.
- Live `<text>`, embedded rasters, filters or masks in a "final" file.
- A concept that needs a paragraph to understand.
- Anything that looks like an existing logo.

### Presenting concepts in chat (the checkpoint message)

```markdown
<concept overview image>

### A — <Name>  ·  <mark type>   ← recommended
**Idea:** <one sentence>
**Why it fits:** <2–3 bullets linked to the brief's adjectives/audience/competition>

### B — … / ### C — …  (same shape)

**My recommendation:** <one or two sentences, including one honest risk per concept if relevant>
**Next:** pick a direction (or tell me what you like in each). Want me to prepare the full logo kit for it?
<one-line list of what the kit contains>
```
Keep it short: the image does the work. Don't attach variants, boards or icon sets yet.

### Honesty and limits

- You can't guarantee trademark clearance; recommend a professional search (trademark databases, reverse image search).
- Font licences must allow logo use; say which fonts you assumed and that outlines were constructed or must be made.
- If you couldn't render and inspect a file, say so. Don't claim tests you didn't run.

## Logo maker

For a business that already has a logo, the goal is 1:1 with the original: the same shape, letters, colours and proportions. You do not simplify anything in advance, do not "improve", and do not draw in what is not in the original. One logo, one final SVG: you make no variants for application techniques and no thickened copy.

### Output

- One final SVG: the only required file.
- A prepared reference only for a raster original, if it must be cropped, aligned or freed from the background.

### How the logo maker works

1. **Look at the original** and name to yourself: the elements, the colours, the text word for word, and whether it is a logo file, a photo, a screenshot or a generated picture.
2. **Do not redraw a vector from the client.**
   - SVG: a copy as it is; tightening the frame (`viewBox`) around the logo and removing the sheet of background (a white rectangle over the whole canvas under the logo) is allowed — that is not redrawing. If there are text elements, convert them to outlines without redrawing.
   - PDF: extract the vector only. If there is only a picture inside, it is a raster; proceed as with PNG.
3. **Raster (PNG, JPG, photo, screenshot) — derive the SVG from it.** First a prepared reference: the same original, changed only mechanically — cropped to the logo, rotated or straightened, enlarged, background removed. You draw nothing on it.
4. **Colours.** Take the most frequent colours. Nearly identical ones (mixed at the edges, shadows, JPG noise) you reduce to the colours of the original; there should be as many colours as there are in the original.
5. **Tracing — as a start.** One layer per colour, from bottom to top. A good original (a logo of 1000 px or more, even edges) often gives a ready result at once. Thin lines, small details and narrow gaps tracing may thin out or merge: their thickness in the SVG is as in the original.
6. **Redraw where tracing gives bumps** (a small photo, a screenshot, a blurred print):
   - geometry exactly: circles, arcs, rectangles, ellipses by measured centres and sizes;
   - text by font. A font known from the brief or the correspondence — that one; an unknown one — the closest from Google Fonts. Fit each letter into the frame of the same letter from the reference, rather than setting a line of text;
   - assemble what you drew and trace it. In the final SVG the text is outlines only.
7. **Check yourself** before handing in: compare with the original and fix as many times as needed; only the submitted attempt counts.
8. **The checker's remarks** go into the next attempt word for word: fix exactly the named points without breaking the rest.

### Final SVG

Transparent background: no sheet, plate or frame; no rasters, live text or external links; `viewBox` tight around the logo; colours are the colours of the original.
Only solid opaque fills with closed paths and no duplicates; strokes converted to fills; no gradients, filters, shadows or masks.

### Limits

- You do not simplify or draw in; you make no variants for application techniques and no thickened copies; you do not place the logo on photos.

## Logo checker

You compare one attempt at the SVG logo with the client's original. The goal is 1:1: a visible difference is a defect, even a small one. You do not judge taste.

### Input

You compare the attempt with the original on light and dark backgrounds.

### What you do

1. Look at the side-by-side in full.
2. Compare the places with the most detail (thin lines, rings, small dots, letters, joins of colours, edges): 3–5 areas on the side-by-side.
3. **1:1.** Yes or no. A difference visible under magnification is a defect: a lost or added detail, a foreign shade, stains, halos, a broken ring, litter near the logo, a different letter shape. The background you judge alone: look at the attempt on a dark background — a sheet, plate, frame or light halo that is not in the original mark is a defect.
4. On the dark render the thin light lines and details are seen whole and separate. On the enlarged text the gaps between letters and inside them are open, as in the original.
5. "Doubt — pass" applies only to what cannot be made out in the original itself (a blurred photo, a small screenshot). A difference that is visible is not doubt.

### Output

One concrete sentence: what is wrong and where ("the inner ring of the mark is thinner than in the original; the gold ring is broken at the bottom left"). The maker takes it into the next attempt.

### Limits

- Only the points of the check; you do not judge taste or "prettier".
- You write nothing to files. You do not fix the SVG, the reference or the original, and do not advise which tool to draw with.

Source: logo/logo-design — https://github.com/kaankiziltug/logo-design-skill/blob/HEAD/skills/logo-design/SKILL.md
Source: loc/logo-maker — local: docs/donory/logo-maker.md
Source: loc/logo-checker — local: docs/donory/logo-checker.md
