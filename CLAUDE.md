# Swiss Re case study: an AI layer for treaty underwriting

Case study page by The Monday Club (themondayclub.studio). Static site, deployed on Vercel from this repo:
every push to `main` goes live at https://swissre-treaty-underwriting.vercel.app.

The owner is a designer, not a developer. Explain steps plainly, one at a time, and show the result
(screenshot or link) instead of describing code.

## How the page is built

- `index.html` is the live page: one file with all markup, CSS and scripts. Assets live in `assets/`.
- `src/page.canvas.html` is the source: the page as generated from the design boards (fixed 1440 px wide).
- `tools/build_responsive.py` turns the source into `index.html`:
  inline styles become classes, large type and spacing become fluid, grids collapse at 1024, 900 and 600 px,
  the four architecture drawings are scaled to fit, and every screenshot, loop and drawing opens in a preview on click.
- After changing `src/page.canvas.html`, run: `python3 tools/build_responsive.py src/page.canvas.html index.html`
- Never edit `index.html` by hand while the source and the build script exist, or the next build overwrites it.
  If the owner decides that code is now the source of truth, rewrite the page as clean components first
  and retire the build script.

## Two views, one page

A sticky bar switches between "Read this case as the underwriter" (light) and "as the architect" (dark, under the hood).
`#architect` in the URL opens the architect view. Both views end in the same call to action.

## Access

`middleware.js` asks for a password (HTTP Basic Auth, any user name). The password is the Vercel environment
variable `SITE_PASSWORD` (Production and Preview). Without it the site answers "This page is not open yet."
Never write a password into the code or into a commit.

## Design rules

- Client: Swiss Re (real name). Nordhang, Calder & Rhee and all people and figures in the screens are fictional.
- Fonts: Lora (headlines), Work Sans (page text), Source Sans 3 and Newsreader (inside product visuals), JetBrains Mono (figures, dates).
- Colour: ink #1C1B19, muted #6E6A63, sidebar beige #F4F3EF, signal blue #2C5A8C. States: rust #B4532F, green #3F7A4A, ochre #8A6514.
  Copper #B5652A marks only what the AI wrote. The architect view background is #1C1B19.
- Corner radius: 20 px for every container that holds a screenshot or visual.
  Architecture drawings: 24 px outer panel, 16 px boxes inside, 12 px for the smallest cards.
- No right angles in connector lines in the drawings; strands are curved.
- Copy: direct, short sentences, no agency speak, no superlatives, no em dashes, no emojis.
- The AI never decides in this product: it prepares, the underwriter decides. Keep that line in every text.

## Design context

Read these before any design or copy work. They hold more detail than the rules above; if they disagree, ask the owner.

- `PRODUCT.md`: who the page is for and why. Primary reader is Swiss Re itself (the underwriting team and whoever signs off); the goal is trust, not a hard conversion. Personality: precise, calm, grounded. Not like a generic AI SaaS landing page, a consulting slide deck or a corporate insurance site. Target WCAG 2.2 AA.
- `DESIGN.md`: the visual system, north star "The Desk and the Engine Room" (light view is the underwriter's desk, dark view the engine room under it). Tokens in the frontmatter, rules in the body, for example: copper only on what the AI wrote, page text in three families (Lora, Work Sans, JetBrains Mono), no drop shadows.
- `.impeccable/design.json` and `.impeccable/live/config.json`: generated for the impeccable skill (design panel and live mode). Regenerate the first with `/impeccable document` when DESIGN.md changes.
- Live mode injects into `index.html`. An accepted variant must be carried over into `src/page.canvas.html` and rebuilt, or the next build drops it.

## Prototype

The clickable prototype the page links to lives as a Claude artifact:
https://claude.ai/artifact/7ZwyghB9kybDDrBK8PmXXt
