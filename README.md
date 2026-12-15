# Industrializing the Discovery in Physics

![How AI industrializes physics research: theory, computation and experiment as islands of increasing height, with waves of AI capability rising around them](figures/cover.jpg)

*Water level: AI capability. Height of each island: verification feedback cost. Theory (formal checking of derivations),
computation (faster, more faithful simulation), experiment (automation speeds up feedback, new instruments capture new
signals). Foundation models drive the loops of scientific research; Nature gives the final verdict.*

A Perspective for *National Science Review*, by Lei Wang, Yong Xu, Hongjun Xiang and Xingao Gong.

## Key points

- **The discovery loop.** An AI agent works in a loop of propose, act, verify and reflect, which is the loop of the
  scientific method. The cost of closing this loop, not intelligence alone, decides how fast AI transforms a field:
  mathematics, verified in bits, went first, while physics must close its loops through Nature.
- **Industrialization of scientific research.** Where loops are cheap and standardized, research runs in parallel and
  at scale, driven by foundation models for science. Physics is industrialized piece by piece, from theory to
  computation to experiment.
- **Much remains for physicists.** Physicists accelerate feedback by shortening loops, create new means of exploration
  by opening loops, and understand the answers.

## Files

- `main.tex`, `refs.bib`: the manuscript; `main.pdf`: the compiled draft.
- `fig_loop.tex` (Fig. 1), `fig_feedback.tex` (Fig. 2): figures, drawn in TikZ.
- `figures/tide/`: the "rising tide" illustrations and the one-page summary slide, generated from Python/SVG.
- `key_idea_tide.pptx`: summary slides in Chinese (the cover above is slide 3).
- `NOTES.md`: the revision log.

## Build

```bash
latexmk -pdf main.tex
```
