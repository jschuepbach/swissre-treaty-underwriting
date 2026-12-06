# Product

## Register

brand

## Users

The primary reader is Swiss Re itself: the treaty underwriting team that took part in the sprint, plus the people around it who sign off (heads of underwriting, IT and architecture, innovation). They read the page to see what was built with them, check that it is described accurately, and decide whether they trust The Monday Club with the next step.

They read it on a work laptop, between deals, with time to go through it properly. They know treaty renewals better than anyone at TMC: intent, wording, SRCC sublimits, broker calls. Anything vague, inflated or technically wrong is spotted at once.

The page serves two readers in one: the underwriter (light view: what the layer does for a renewal) and the architect (dark view, "under the hood": how it is built, what it touches, what it never stores). A sticky bar switches between them; `#architect` opens the architect view directly.

Later the same page may become a public TMC case for other insurers and reinsurers. Until then it stays behind a password.

## Product Purpose

A case study of an AI layer for treaty underwriting. The layer reads along in the tools the team already uses (mail, Teams, notes, wording), shows where a deal stands, and flags deviations from the underwriting intent. It prepares; the underwriter decides.

The page exists to build trust: in the concept, in the accuracy of what is shown, and in TMC as a partner for AI in insurance. There is no hard conversion goal. The close invites the conversation to continue: the concept is meant to be passed around inside Swiss Re to start conversations and collect feedback, nothing beyond that is agreed. Main action "Open the prototype" (a clickable Claude artifact), secondary "Continue the conversation" (studio email). The "Book a fit call" close belongs to a later public version of the page.

Success: someone at Swiss Re reads it end to end, finds nothing to correct, and forwards it internally as a fair account of the work.

## Brand Personality

Precise, calm, grounded. It should feel like a well-run underwriting desk: exact, unhurried, nothing oversold.

Voice: direct, short sentences. Specific nouns and real-shaped figures (96 hours, not "faster"; a named clause, not "complex documents"). No agency speak, no superlatives, no em dashes, no emojis. The line "the AI prepares, the underwriter decides" holds in every text.

Emotional goal: the reader feels understood (the problem is described the way they would describe it) and in control (nothing in the product takes a decision away from them).

## Anti-references

- Generic AI SaaS landing pages: gradients, glowing orbs, sparkle icons, "revolutionize underwriting" hype, AI shown as the hero.
- Consulting slide decks: Big-4 frameworks, 2x2 matrices, boxy corporate PowerPoint layouts, maturity curves.
- Corporate insurance websites: stock photos of handshakes and skylines, navy and gold, legal tone.

## Design Principles

1. **The AI prepares, the underwriter decides.** Every screen, drawing and sentence keeps the human as the decision maker. Copper marks only what the AI wrote, so the reader always sees where the machine stops.
2. **Show the work, not claims.** Real screens, loops and architecture drawings carry the argument. If a sentence cannot point at something visible, cut it.
3. **Accurate to the people who know best.** The reader is the expert. Figures, terms and flows must survive a senior underwriter's reading. Fictional names (Nordhang, Calder & Rhee) protect real deals without making the content vague.
4. **One page, two readers.** Underwriter and architect get their own view of the same story and meet at the same call to action. Neither view should need the other to make sense.
5. **Calm density.** The audience reads for hours. Dense content is fine when hierarchy, rhythm and line length make it easy to scan and return to.

## Accessibility & Inclusion

Target WCAG 2.2 AA:

- Body text at least 4.5:1 contrast, large text at least 3:1, in both the light and the dark view. Muted greys on beige and on #1C1B19 are the risk points.
- Full keyboard access, including the view switch and the screenshot preview (open, close, focus return).
- Loops and motion respect `prefers-reduced-motion`; nothing essential is only shown in motion.
- Meaningful alt text on every screenshot and drawing. State colours (rust, green, ochre) are never the only carrier of meaning.
