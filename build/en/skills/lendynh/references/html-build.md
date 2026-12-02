# HTML build

Read at step 7 of SKILL.md: how the screen texts become one finished HTML file.

## One-file HTML landing [NO DONOR]

Source: spec 5 (LANDING) and the MAP.md row. The spec text itself is not in the cache; points the row does not state are marked.

- One file. Opens by double click, no build step, no server.
- Works on a phone and on a desktop screen: one layout that adapts to the width (`<meta name="viewport" content="width=device-width, initial-scale=1">`), no horizontal scroll on a narrow phone.
- Styles are inline in the file (one `<style>` block). The only external resource allowed is fonts.
- Colours, fonts and the logo come only from `kartky/DESIGN.md`. No colour, font or logo is invented or taken from anywhere else. The logo is the SVG written by `brend`, placed inline.
- Texts come from `kartky/LANDING.md` as written; the build does not change a word.
- One target action: the `target_action` of the card. Every button and the form lead to it; no second competing action.
- A file without a server cannot send a form. The button leads to where the owner already takes requests: a Google Form or Tally link, Telegram, Viber or a phone number. Ask the owner for the link. The form of up to three fields lives there; field rules: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/test-popytu/references/intake.md.
- `kartky/DESIGN.md` is empty: run the `бренд` command first.

Last check before output: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/spilne/dyzain.md and https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/spilne/dyzain/antislop.md (section "Anti-Slop Web", pre-flight), against `kartky/DESIGN.md`.

## Screen sets [NO DONOR]

Source: spec 8, "no donor". The spec section is not in the cache, so the sets below only reuse the screen names of the two donors (the 11 sections in screens-copy.md and the wireframe sections of the StoryBrand donor) and mark what differs. The order of screens: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/kartky/LANDING.md.

[NEEDS DECISION: the exact screen list for a service and for a product; spec 8 lists them as "no donor" without the lists. Meanwhile: the working lists below.]

- Service set (working list): hero; problem; outcome; how it works (the plan, 3 steps); proof; objections; price; request form.
- Product set (working list): hero; problem; outcome; what is in it (the value stack); proof; objections and guarantee; price; request form.
