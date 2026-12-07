---
name: An AI layer for treaty underwriting
description: Swiss Re case study by The Monday Club, read as an underwriter or as an architect.
colors:
  ink: "#1C1B19"
  ink-text: "#1A1A1A"
  muted-text: "#1E1E1EB8"
  stone: "#6E6A63"
  page-white: "#FFFFFF"
  desk-beige: "#F4F3EF"
  thumb-stone: "#EDEBE6"
  signal-blue: "#2C5A8C"
  judgement-red: "#B4202E"
  margin-copper: "#B5652A"
  margin-copper-on-ink: "#D9843F"
  state-rust: "#B4532F"
  state-green: "#3F7A4A"
  state-ochre: "#8A6514"
  engine-text: "#F2F0EB"
  engine-muted: "#F2F0EBA8"
  strand-grey: "#B9B4AA"
typography:
  display:
    fontFamily: "Lora, Georgia, serif"
    fontSize: "80px"
    fontWeight: 500
    lineHeight: 1.05
    letterSpacing: "-0.02em"
  headline:
    fontFamily: "Lora, Georgia, serif"
    fontSize: "48px"
    fontWeight: 500
    lineHeight: 1.1
    letterSpacing: "-0.02em"
  title:
    fontFamily: "Lora, Georgia, serif"
    fontSize: "34px"
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: "-0.02em"
  body-lead:
    fontFamily: "Work Sans, system-ui, sans-serif"
    fontSize: "20px"
    fontWeight: 400
    lineHeight: 1.55
  body:
    fontFamily: "Work Sans, system-ui, sans-serif"
    fontSize: "18px"
    fontWeight: 400
    lineHeight: 1.55
  label:
    fontFamily: "Work Sans, system-ui, sans-serif"
    fontSize: "13px"
    fontWeight: 400
    letterSpacing: "0.06em"
  figure:
    fontFamily: "JetBrains Mono, ui-monospace, monospace"
    fontSize: "12px"
    fontWeight: 400
  wordmark:
    fontFamily: "Bricolage Grotesque, Work Sans, sans-serif"
    fontSize: "22px"
    fontWeight: 800
    letterSpacing: "-0.02em"
rounded:
  screenshot: "4px"
  small: "8px"
  card: "12px"
  box: "16px"
  visual: "20px"
  panel: "24px"
  control: "14px"
  control-inner: "10px"
  pill: "999px"
spacing:
  page-gutter: "80px"
  page-gutter-phone: "20px"
  visual-inset: "40px"
  visual-inset-phone: "12px"
  bar-height: "64px"
components:
  button-primary:
    backgroundColor: "{colors.ink-text}"
    textColor: "{colors.page-white}"
    rounded: "{rounded.control}"
    padding: "0 24px"
    height: "48px"
  button-primary-on-ink:
    backgroundColor: "{colors.engine-text}"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    padding: "0 24px"
    height: "48px"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.ink-text}"
    rounded: "{rounded.control}"
    padding: "0 24px"
    height: "48px"
  button-phone:
    rounded: "{rounded.control-inner}"
    padding: "0 12px"
    height: "34px"
  bar-button:
    backgroundColor: "{colors.ink-text}"
    textColor: "{colors.page-white}"
    rounded: "12px"
    padding: "0 14px"
    height: "38px"
  bar-button-on-ink:
    backgroundColor: "{colors.engine-text}"
    textColor: "{colors.ink}"
    rounded: "12px"
    padding: "0 14px"
    height: "38px"
  view-switch:
    backgroundColor: "rgba(255,255,255,.6)"
    textColor: "{colors.muted-text}"
    rounded: "19px"
    padding: "5px 5px 5px 16px"
  view-switch-on-ink:
    backgroundColor: "rgba(28,27,25,.55)"
    textColor: "{colors.engine-muted}"
    rounded: "19px"
    padding: "5px 5px 5px 16px"
  view-switch-thumb:
    backgroundColor: "{colors.ink-text}"
    textColor: "{colors.page-white}"
    rounded: "{rounded.control-inner}"
    padding: "8px 16px"
  view-switch-thumb-on-ink:
    backgroundColor: "{colors.thumb-stone}"
    textColor: "{colors.ink}"
    rounded: "{rounded.control-inner}"
    padding: "8px 16px"
  loop-control:
    backgroundColor: "rgba(242,240,235,.92)"
    textColor: "{colors.ink}"
    rounded: "12px"
    size: "32px"
  visual-container:
    backgroundColor: "{colors.desk-beige}"
    rounded: "{rounded.visual}"
    padding: "40px 0 0 40px"
  accordion-stage:
    backgroundColor: "{colors.desk-beige}"
    rounded: "{rounded.visual}"
    padding: "28px"
  architecture-panel:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.engine-text}"
    rounded: "{rounded.panel}"
---

# Design System: An AI layer for treaty underwriting

## 1. Overview

**Creative North Star: "The Desk and the Engine Room"**

The page has two floors. The light view is the underwriter's desk: white paper, Lora headlines, real recordings and screens of the prototype set into calm beige frames, and a short paragraph beside each one saying what the AI prepares and what the underwriter decides. The dark view is the engine room underneath: the same story told on ink #1C1B19, with architecture drawings, curved strands between systems, and plain statements about what is read, what is stored, and what never leaves. A view switch floating at the bottom of the screen moves the reader between floors; both floors end at the same call to action.

The system is precise, calm and grounded. Density is welcome because the reader is an underwriter who reads for hours; hierarchy, generous section spacing and capped line lengths keep it scannable. Colour is restrained: ink and paper carry the page, signal blue marks interaction and focus, and margin copper appears only where the AI wrote something. Nothing glows and nothing is decorated for its own sake. The only gradients are two quiet surface tints: the glass of the view switch and the charcoal sheen of the architecture panels. Neither carries colour.

This system rejects generic AI SaaS landing pages (gradients, glowing orbs, sparkle icons, "revolutionize underwriting" hype), consulting slide decks (Big-4 frameworks, 2x2 matrices, boxy corporate PowerPoint layouts), and corporate insurance websites (stock photos of handshakes and skylines, navy and gold, legal tone).

The page is generated: `src/page.canvas.html` (fixed 1440 px, inline styles from the design boards) is built into `index.html` by `tools/build_responsive.py`, which turns inline styles into classes and makes large type and spacing fluid. The main layout steps are 1024, 900 and 600 px; a few components have their own steps (1535 px section nav labels, 1100 px architecture rows, 720 px bar actions, 420 px wordmark). Tokens here describe the 1440 px source values; the build scales them down. Phone values are listed where they differ.

**Key Characteristics:**
- Two floors, one story: light desk view and dark engine-room view, switched by a floating control at the bottom edge.
- Real artefacts carry the argument: recordings of the prototype as muted loops, screenshots and architecture drawings, all clickable to enlarge.
- Serif headlines (Lora 500) over a humanist sans body (Work Sans), mono only for figures and dates.
- Restrained colour: ink and paper, one interaction blue, copper reserved for the AI's own words.
- Flat surfaces, tonal layering and 1px rings; no drop shadows on the page itself.
- Fluid type and spacing from a 1440 px source; grids collapse at 1024, 900 and 600 px. On phones the page gets its own compact sizes (20px gutter, 34px buttons, 4:5 crops of the recordings).
- Motion follows the story, one movement per kind of content: headlines get a soft focus pull, copy and cards rise in short staggers, prototype screens slide into their frame from the corner where they are cropped, architecture drawings open left to right, colour columns grow. Two signature moments: the goal statement rising line by line out of its masks, and the view switch, where the pressed pill grows into the next page's background. Nothing is hidden without the script, everything stands still under reduced motion, and content entering from above appears without motion.

## 2. Colors

A restrained palette of ink and paper, with one interaction colour and one colour that belongs to the AI alone.

### Primary
- **Ink** (#1C1B19): the engine-room background, the view switch track, architecture panels, and the canonical text ink inside drawings and product visuals. The light view's body text currently renders as the board's near-identical #1A1A1A (Ink Text); treat both as the same role.
- **Signal Blue** (#2C5A8C): interaction and focus. Focus rings (2px outline, 2px offset), links inside visuals, the active thread in drawings. Never decorative.

- **Judgement Red** (#B4202E): one word, once: "judgement" in the hero headline. It names what stays human. It is not an accent colour and appears nowhere else.

### Secondary
- **Margin Copper** (#B5652A, on ink #D9843F): marks only what the AI wrote: summaries, drafts, flags, the "READY" state. A reader should be able to cover every copper element and see exactly what the human produced.

### Tertiary
- **State Rust** (#B4532F): deviation from intent, open risk.
- **State Green** (#3F7A4A): agreed, in line with intent.
- **State Ochre** (#8A6514): pending, needs a decision.
These live inside product visuals as status markers. They always come with a word or icon; colour is never the only carrier.

### Neutral
- **Page White** (#FFFFFF): the desk view background.
- **Desk Beige** (#F4F3EF): the frame behind every screenshot and visual in the desk view, and the prototype's sidebar. It is a frame colour, not a page background.
- **Thumb Stone** (#EDEBE6): the active thumb of the view switch, light dividers.
- **Muted Text** (#1E1E1E at 72%): lead paragraphs, supporting copy and labels in the desk view (about 6.5:1 on white).
- **Stone** (#6E6A63): figure captions and small mono figures.
- **Engine Text** (#F2F0EB) and **Engine Muted** (#F2F0EB at 66%): headline and body text in the engine room (body about 7:1 on ink).
- **Strand Grey** (#B9B4AA): connector strands and dots in the architecture drawings.

### Named Rules
**The Copper Belongs to the Machine Rule.** Margin Copper appears only on content the AI produced. Never on buttons, headings, links, decoration or TMC branding. If copper marks something a person wrote, it is a bug.

**The Paper Not Beige Rule.** The page background is white (desk) or ink (engine room). Desk Beige frames visuals; it never becomes the body background.

## 3. Typography

**Display Font:** Lora (with Georgia, serif)
**Body Font:** Work Sans (with system-ui, sans-serif)
**Label/Mono Font:** JetBrains Mono, for figures and dates only

**Character:** a bookish, slightly warm serif for the argument, a plain humanist sans for the explanation. It reads like a well-edited internal memo, not a magazine and not a SaaS homepage.

Two more families exist on the page with fixed, narrow jobs: **Source Sans 3** and **Newsreader** render inside the product visuals (they are the prototype's own type), and **Bricolage Grotesque 800** is the "monday club" wordmark only.

### Hierarchy
- **Display** (Lora 500, 80px at 1440 px, line-height 1.05, -0.02em): the single hero headline. One per view. The emphasis word "judgement" in Judgement Red is the only coloured display type on the page.
- **Headline** (Lora 500, 48px, line-height 1.1, -0.02em, max 860px): section headlines. Often two lines, the second completing the first ("Six views of one deal, / each with a clear purpose.").
- **Goal Statement** (Lora 400, 104px at 1440 px, line-height 1.02, -0.025em): the interstitial sentence between intro and views, rising line by line out of its masks. On phones it stays the largest type in the view, clamp(26px, 8.5vw, 40px) with line-height 1.08 and no first-line indent, so it always reads larger than the section titles.
- **Title** (Lora 500, 34px, line-height 1.2, -0.02em): the six views and the architecture sub-sections.
- **Phone sizes** (600 px and below): section headlines 28px, titles 24px. Forced desktop line breaks in headings are dropped below 900 px; the browser balances the lines instead.
- **Body Lead** (Work Sans 400, 20px, line-height 1.55, max 760px, Muted Text): the hero subline only.
- **Body** (Work Sans 400, 18px, line-height 1.55): all running copy. Keep measure at or under 70ch.
- **Label** (Work Sans 400, 13px, uppercase, 0.06em): the hero meta rows (Industry, Outcome, Format, Role of AI) and figure kickers in drawings. Short labels only, never sentences.
- **Figure** (JetBrains Mono 400, 12px, Stone): numbers, dates, percentages, hex values. Never prose.
- **Footnote** (Work Sans 400, 13px, line-height 1.55, Muted Text or Engine Muted at 55%): one sentence at the very end of each view saying which names and figures are fictional. Nothing else.

### Named Rules
**The Three Voices Rule.** Page text uses exactly three families: Lora, Work Sans, JetBrains Mono. Source Sans 3 and Newsreader stay inside product visuals; Bricolage stays in the wordmark. The one deliberate exception is the view switch, set in Source Sans 3 because it reads as a control of the product. Any other page-level UI in a fourth family is a leak to fix.

**The Mono Is For Numbers Rule.** JetBrains Mono marks figures and dates. It is not shorthand for "technical"; the engine room is written in Work Sans like the desk.

## 4. Elevation

The page is flat. Depth comes from tonal layering (white page, beige frame, screenshot on top) and from 1px rings, not from drop shadows. Screenshots sit inside their frame with a hairline ring (`0 0 0 1px rgba(0,0,0,.06)`); the hero device frame uses a 2px light ring. Blur is used in exactly two places that float over content: the sticky top bar and the view switch at the bottom. The one small shadow on the page is the pause button on the loops (`0 1px 2px rgba(0,0,0,.12)`), which has to stay visible over any frame of the recording.

### Shadow Vocabulary
- **Hairline ring** (`box-shadow: 0 0 0 1px rgba(0,0,0,.06)`): edges of screenshots inside a beige frame.
- **Inset ring on ink** (`box-shadow: inset 0 0 0 1px rgba(255,255,255,.1)`): the view switch and panels on the ink background.
- **Bar material** (`background: rgba(255,255,255,.62)` or `rgba(28,27,25,.55)`; `backdrop-filter: blur(8px) saturate(1.6)`): the sticky top bar.
- **Switch glass** (`linear-gradient(180deg, rgba(255,255,255,.72), rgba(255,255,255,.5))` on the desk, `linear-gradient(180deg, rgba(46,44,41,.62), rgba(28,27,25,.5))` in the engine room; same blur as the bar; inset 1px ring plus a 1px top highlight): the floating view switch only.

### Named Rules
**The Flat Desk Rule.** No soft drop shadows on cards, figures or buttons. If something needs to sit higher, give it a different tone or a 1px ring. Blur is reserved for the two controls that float over content.

## 5. Components

### Buttons
Quiet, with soft square corners (14px, not a pill). The full-size buttons sit at the end of the story, not in the middle of it; mid-page there is no call to action.
- **Shape:** 14px corners, 48px tall, Work Sans 500 16px.
- **Primary ("Open prototype" in the close):** Ink Text fill with white text on the desk; Engine Text fill with ink text in the engine room. Padding 0 24px.
- **Secondary ("Continue conversation"):** transparent with a 1px ring (rgba(0,0,0,.16) on white, rgba(255,255,255,.22) on ink), ink or engine text. Padding 0 24px. Hover fills Desk Beige on white, rgba(255,255,255,.06) on ink.
- **Hover:** the label rolls up to a second line, the arrow leaves top right and a new one enters bottom left (500ms, cubic-bezier(.22,1,.36,1)); the speech bubble of "Continue conversation" types three dots. Focus shows the same movement. Under reduced motion nothing moves.
- **Focus:** 2px Signal Blue outline, 3px offset.
- **Phones (600 px and below):** the closing buttons take the size of the top bar button: 34px tall, 10px corners, padding 0 12px, 13px text, 14px icons. An invisible margin keeps the tap area at 44px.

### Top Bar
Sticky at the top, 64px tall, side padding clamp(16px, 5.5vw, 80px), Bar material. Wordmark left (Bricolage 800, 22px). Right: "Continue conversation" as a text button and "Open prototype" as a small filled button, both 38px tall, 12px corners, padding 0 14px, Work Sans 500 14px. Fill Ink Text on the desk, Engine Text in the engine room; the text button gets a faint tint on hover. From 720 px down only "Open prototype" stays; on phones it shrinks to 34px, 10px corners, 13px text, with a 44px tap area. Below 420 px the wordmark is hidden and the button centres.

### View Switch (signature component)
A segmented control floating at the bottom centre of the screen, 20px above the edge (plus the safe area): "Read this case as" followed by "an underwriter" / "an architect". It sits on Switch glass with 19px corners and padding 5px 5px 5px 16px. The track itself is transparent; only the 10px thumb marks the active view: Ink Text with white text on the desk, Thumb Stone (#EDEBE6) with ink text in the engine room. The thumb slides by clip-path (500ms, cubic-bezier(.22,1,.36,1)). Labels in Source Sans 3 15px (600 when active, Muted Text or Engine Muted otherwise); this is the one place a prototype face appears in page UI, because the switch reads as part of the product. `#architect` in the URL opens the engine room on load.

Switching grows the pressed pill (clip-path, 760ms, cubic-bezier(.76,0,.24,1)) into a full cover in the next page's colour, ink one way, white the other; the view swaps underneath, the cover fades in 360ms and the new view rises in. The switch stays above the cover and changes colour with it. Under reduced motion the switch is instant.

On phones (600 px and below) the switch becomes a bar fixed to the bottom edge, edge to edge: no corners, padding 8px 20px plus the safe area, a 1px top hairline (rgba(0,0,0,.08), on ink rgba(255,255,255,.12)) instead of the ring. The lead shortens to "Read", the two options spread across the width with 10px 14px padding. Each view gets 72px of extra room at the end so the bar never covers the last lines.

### Section Nav
Fixed at the left edge from 1024px: one 1px tick per section, the active one twice as long with its number (JetBrains Mono 11px) and label (Work Sans 13px, 500). Hovered and focused items show their label too. "00 Intro" returns to the top. Full labels from 1536px; between 1024 and 1535px only ticks, labels appear on hover on a small chip so they never sit on the text. Each view has its own list.

### Visual Containers
- **Corner Style:** 20px for every container that holds a screenshot, loop or visual; 16px on phones.
- **Background:** Desk Beige (#F4F3EF) in the desk view.
- **Inset:** the screenshot bleeds off the bottom-right edge: 40px top and left inset, 0 right and bottom, with the screenshot's top-left corner at 8px. On phones the inset is 12px.
- **Phone crops:** recordings that are wide on desktop are cropped to 4:5 on phones (object-fit cover), anchored top left. Each video sets `--fx` for the horizontal anchor, so the crop shows the part of the screen the paragraph talks about. The hero laptop becomes a plain 4:5 crop of its screen without the device frame.
- **Still screens on phones:** a still screenshot that is already a self-contained card (view 02, the question bar) drops the frame inset and sits with even padding (20px 16px) inside the beige frame, without the enlarge badge.
- **Behaviour:** every screenshot, loop and drawing opens enlarged in a preview on click.

### Demo Loops
Real recordings of the prototype as muted, looping video (`playsinline`, `preload="none"`, with a webp poster). They start when they come into view and pause when they leave it. A 32px pause/play button (12px corners, rgba(242,240,235,.92), ink icon) sits 12px from the bottom-right corner; it shows on hover, on focus and while paused, and stays visible on touch screens (WCAG 2.2.2). Under reduced motion the loops wait on their settled frame until the reader presses play. Asset file names are content hashes, because `/assets/*` is cached as immutable.

### AI Layer Accordion
The five verbs of the AI layer (Reads, Summarises, Distils, Compares, Links) stack on the left as large Lora type (clamp(30px, 3.1vw, 44px), #8F8A81, Ink Text when open or hovered). Hover, focus or tap opens one entry like an accordion (grid rows 0fr to 1fr, 500ms): a 18px semibold title and a short Muted Text paragraph, max 46ch. On the right a sticky stage (Desk Beige, 20px corners, 28px padding, 96px from the top) shows the product card for the open verb; cards cross-fade with a small rise and blur (350 to 550ms). Below 900 px the stage moves under the open entry (16px corners, 16px padding). Under reduced motion nothing animates.

### Architecture Drawings
Engine-room figures on Ink. Outer panel 24px radius, boxes inside 16px, smallest cards 12px. Connectors are curved strands in Strand Grey with small dots; no right angles, ever. Kickers in uppercase Label style. Copper only on the AI's own output inside the drawing.

### Meta Rows
The hero's four facts (Industry, Outcome, Format, Role of AI): an uppercase Label on the left, Work Sans body value on the right, separated by hairline rules. Used once, under the hero device.

### Footnote
One line at the end of each view, before the page ends: which names and figures are fictional. Footnote type, 64px bottom padding. It holds no other copy.

## 6. Do's and Don'ts

### Do:
- **Do** keep the line "the AI prepares, the underwriter decides" visible in every section: a copper element for what the AI made, a plain-ink sentence for what the person decides.
- **Do** use 20px radius on every visual container, and 24 / 16 / 12px for panel, box and card inside drawings.
- **Do** draw connector strands as curves. Right-angle connectors are prohibited.
- **Do** hold body text at 4.5:1 or better in both views: Muted Text (#1E1E1E at 72%) on white, Engine Muted (#F2F0EB at 66%) on ink. Never lighter.
- **Do** pair every state colour (rust, green, ochre) with a word or icon.
- **Do** edit `src/page.canvas.html` and rebuild; never hand-edit `index.html`.
- **Do** use real-shaped figures and names (96 hours, SRCC sublimit, Nordhang Property Cat XL Layer 2), all fictional except Swiss Re.
- **Do** check every change at 375 px: one-line goal statement lines, 4:5 crops showing the right part of the screen, the bottom switch not covering text, tap areas at 44px.
- **Do** give every loop a pause control and let it rest under reduced motion.

### Don't:
- **Don't** look like a generic AI SaaS landing page: no colourful gradients, glowing orbs, sparkle icons or "revolutionize underwriting" hype. The two neutral surface tints (switch glass, panel sheen) are the only gradients allowed. The orb in the drawings is a status mark, not a hero.
- **Don't** look like a consulting slide deck: no Big-4 frameworks, 2x2 matrices or boxy corporate PowerPoint layouts.
- **Don't** look like a corporate insurance website: no stock photos of handshakes and skylines, no navy and gold, no legal tone.
- **Don't** use Margin Copper for anything a person wrote, or for TMC branding, buttons or decoration.
- **Don't** add drop shadows to cards, figures or buttons; use tone or a 1px ring.
- **Don't** blow buttons up on phones; they follow the 34px top bar button, not the 48px desktop size.
- **Don't** introduce a fourth page font, or use JetBrains Mono for anything that is not a number or a date.
- **Don't** put uppercase tracked kickers above every section heading; labels belong in meta rows and drawings.
- **Don't** use em dashes or emojis in any copy.
