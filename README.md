# Swiss Re case study

Static page. `index.html` holds both views (as the underwriter, as the architect), `assets/` the loops and screens.
Generated from the design canvas boards Case-Study-v2, Case-Study-v2b and Case-Study-v2-architecture-dark.

## Responsive build

`src/page.canvas.html` is the page as generated from the design boards (fixed 1440 px).
`tools/build_responsive.py src/page.canvas.html index.html` turns it into the responsive `index.html`:
inline styles become classes, large type and spacing become fluid, grids collapse at 1024, 900 and 600 px,
and the architecture figures are scaled to fit. Edit the source, then run the build again.
