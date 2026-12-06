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
  visual-inset: "40px"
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
    padding: "0 20px"
    height: "48px"
  view-switch:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.engine-text}"
    rounded: "{rounded.control}"
    padding: "4px"
  view-switch-thumb:
    backgroundColor: "{colors.thumb-stone}"
    textColor: "{colors.ink}"
    rounded: "{rounded.control-inner}"
    padding: "8px 16px"
  visual-container:
    backgroundColor: "{colors.desk-beige}"
    rounded: "{rounded.visual}"
    padding: "40px 0 0 40px"
  architecture-panel:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.engine-text}"
    rounded: "{rounded.panel}"
---

# Design System: An AI layer for treaty underwriting

## 1. Overview

**Creative North Star: "The Desk and the Engine Room"**

The page has two floors. The light view is the underwriter's desk: white paper, Lora headlines, real screens of the prototype set into calm beige frames, and a short paragraph beside each one saying what the AI prepares and what the underwriter decides. The dark view is the engine room underneath: the same story told on ink #1C1B19, with architecture drawings, curved strands between systems, and plain statements about what is read, what is stored, and what never leaves. A sticky view switch moves the reader between floors; both floors end at the same call to action.

The system is precise, calm and grounded. Density is welcome because the reader is an underwriter who reads for hours; hierarchy, generous section spacing and capped line lengths keep it scannable. Colour is restrained: ink and paper carry the page, signal blue marks interaction and focus, and margin copper appears only where the AI wrote something. Nothing glows, nothing gradients, nothing is decorated for its own sake.

This system rejects generic AI SaaS landing pages (gradients, glowing orbs, sparkle icons, "revolutionize underwriting" hype), consulting slide decks (Big-4 frameworks, 2x2 matrices, boxy corporate PowerPoint layouts), and corporate insurance websites (stock photos of handshakes and skylines, navy and gold, legal tone).

The page is generated: `src/page.canvas.html` (fixed 1440 px, inline styles from the design boards) is built into `index.html` by `tools/build_responsive.py`, which turns inline styles into classes, makes large type and spacing fluid, and collapses grids at 1024, 900 and 600 px. Tokens here describe the 1440 px source values; the build scales them down.

**Key Characteristics:**
- Two floors, one story: light desk view and dark engine-room view, switched by a sticky bar.
- Real artefacts carry the argument: prototype screenshots, loops and architecture drawings, all clickable to enlarge.
- Serif headlines (Lora 500) over a humanist sans body (Work Sans), mono only for figures and dates.
- Restrained colour: ink and paper, one interaction blue, copper reserved for the AI's own words.
- Flat surfaces, tonal layering and 1px rings; no drop shadows on the page itself.
- Fluid type and spacing from a 1440 px source; grids collapse at 1024, 900 and 600 px.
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
- **Title** (Lora 500, 34px, line-height 1.2, -0.02em): the six views and the architecture sub-sections.
- **Body Lead** (Work Sans 400, 20px, line-height 1.55, max 760px, Muted Text): the hero subline only.
- **Body** (Work Sans 400, 18px, line-height 1.55): all running copy. Keep measure at or under 70ch.
- **Label** (Work Sans 400, 13px, uppercase, 0.06em): the hero meta rows (Industry, Outcome, Format, Role of AI) and figure kickers in drawings. Short labels only, never sentences.
- **Figure** (JetBrains Mono 400, 12px, Stone): numbers, dates, percentages, hex values. Never prose.

### Named Rules
**The Three Voices Rule.** Page text uses exactly three families: Lora, Work Sans, JetBrains Mono. Source Sans 3 and Newsreader stay inside product visuals; Bricolage stays in the wordmark. Any page-level UI in a fourth family is a leak to fix.

**The Mono Is For Numbers Rule.** JetBrains Mono marks figures and dates. It is not shorthand for "technical"; the engine room is written in Work Sans like the desk.

## 4. Elevation

The page is flat. Depth comes from tonal layering (white page, beige frame, screenshot on top) and from 1px rings, not from drop shadows. Screenshots sit inside their frame with a hairline ring (`0 0 0 1px rgba(0,0,0,.06)`); the hero device frame uses a 2px light ring. The only blur on the page is the sticky view bar, which keeps the content legible beneath it while scrolling.

### Shadow Vocabulary
- **Hairline ring** (`box-shadow: 0 0 0 1px rgba(0,0,0,.06)`): edges of screenshots inside a beige frame.
- **Inset ring on ink** (`box-shadow: inset 0 0 0 1px rgba(255,255,255,.1)`): the view switch and panels on the ink background.
- **Bar material** (`background: rgba(255,255,255,.86)` or `rgba(28,27,25,.82)`; `backdrop-filter: saturate(1.4) blur(14px)`): the sticky view bar only.

### Named Rules
**The Flat Desk Rule.** No soft drop shadows on cards, figures or buttons. If something needs to sit higher, give it a different tone or a 1px ring.

## 5. Components

### Buttons
Quiet, with soft square corners (14px, not a pill); they sit at the end of the story, not in the middle of it.
- **Shape:** 14px corners, 48px tall, Work Sans 500 16px.
- **Primary ("Open the prototype" in the close):** Ink Text fill with white text on the desk; Engine Text fill with ink text in the engine room. Padding 0 24px.
- **Secondary ("Continue the conversation", and "Open the prototype →" mid-page):** transparent with a 1px ring (rgba(0,0,0,.16) on white, rgba(255,255,255,.22) on ink), ink or engine text. Padding 0 20 to 24px.
- **Focus:** 2px Signal Blue outline, 2px offset.

### View Switch (signature component)
A segmented control in the sticky bar without its own track: only the 10px thumb marks the active view: "as an underwriter" / "as an architect". Ink track (#1C1B19) with an inset 1px ring, a Thumb Stone (#EDEBE6) thumb that slides to the active option, Source Sans 3 15px labels (600 when active). Padding 4px track, 8px 16px per option. The bar is 64px tall with 80px side padding at 1440 px. `#architect` in the URL opens the engine room on load. Switching grows the pressed pill (clip-path, 760ms, cubic-bezier(.76,0,.24,1)) into a full cover in the next page's colour, ink one way, white the other; the view swaps underneath, the cover fades in 360ms and the new view rises in. The bar stays above the cover and changes colour with it. Under reduced motion the switch is instant.

### Section Nav
Fixed at the left edge from 1024px: one 1px tick per section, the active one twice as long with its number (JetBrains Mono 11px) and label (Work Sans 13px, 500). Hovered and focused items show their label too. "00 Intro" returns to the top. Full labels from 1536px; between 1024 and 1535px only ticks, labels appear on hover on a small chip so they never sit on the text. Each view has its own list.

### Visual Containers
- **Corner Style:** 20px for every container that holds a screenshot, loop or visual.
- **Background:** Desk Beige (#F4F3EF) in the desk view.
- **Inset:** the screenshot bleeds off the bottom-right edge: 40px top and left inset, 0 right and bottom, with the screenshot's top-left corner at 8px.
- **Behaviour:** every screenshot, loop and drawing opens enlarged in a preview on click.

### Architecture Drawings
Engine-room figures on Ink. Outer panel 24px radius, boxes inside 16px, smallest cards 12px. Connectors are curved strands in Strand Grey with small dots; no right angles, ever. Kickers in uppercase Label style. Copper only on the AI's own output inside the drawing.

### Meta Rows
The hero's four facts (Industry, Outcome, Format, Role of AI): an uppercase Label on the left, Work Sans body value on the right, separated by hairline rules. Used once, under the hero device.

### Navigation
Only the sticky bar: wordmark left (Bricolage 800, 22px), "Read this case" plus the view switch right. Translucent white over the desk, translucent ink over the engine room, both with the bar blur.

## 6. Do's and Don'ts

### Do:
- **Do** keep the line "the AI prepares, the underwriter decides" visible in every section: a copper element for what the AI made, a plain-ink sentence for what the person decides.
- **Do** use 20px radius on every visual container, and 24 / 16 / 12px for panel, box and card inside drawings.
- **Do** draw connector strands as curves. Right-angle connectors are prohibited.
- **Do** hold body text at 4.5:1 or better in both views: Muted Text (#1E1E1E at 72%) on white, Engine Muted (#F2F0EB at 66%) on ink. Never lighter.
- **Do** pair every state colour (rust, green, ochre) with a word or icon.
- **Do** edit `src/page.canvas.html` and rebuild; never hand-edit `index.html`.
- **Do** use real-shaped figures and names (96 hours, SRCC sublimit, Nordhang Property Cat XL Layer 2), all fictional except Swiss Re.

### Don't:
- **Don't** look like a generic AI SaaS landing page: no gradients, glowing orbs, sparkle icons or "revolutionize underwriting" hype. The orb in the drawings is a status mark, not a hero.
- **Don't** look like a consulting slide deck: no Big-4 frameworks, 2x2 matrices or boxy corporate PowerPoint layouts.
- **Don't** look like a corporate insurance website: no stock photos of handshakes and skylines, no navy and gold, no legal tone.
- **Don't** use Margin Copper for anything a person wrote, or for TMC branding, buttons or decoration.
- **Don't** add drop shadows to cards, figures or buttons; use tone or a 1px ring.
- **Don't** introduce a fourth page font, or use JetBrains Mono for anything that is not a number or a date.
- **Don't** put uppercase tracked kickers above every section heading; labels belong in meta rows and drawings.
- **Don't** use em dashes or emojis in any copy.
