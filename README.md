# Industrialization of Discovery in Physics

![How AI industrializes physics research: theory, computation and experiment as islands of increasing height, with waves of AI capability rising around them](figures/cover.jpg)

*Water level: AI capability. Height of each island: verification feedback cost. Theory (formal checking of derivations),
computation (faster, more faithful simulation), experiment (automation speeds up feedback, new instruments capture new
signals). Foundation models drive the loops of scientific research; Nature gives the final verdict.*

A Perspective for *National Science Review*, by Lei Wang, Yong Xu, Hongjun Xiang and Xingao Gong.

## Key points

- **The discovery loop.** The discovery loop of a foundation model and its verifiers is, at its core, the loop of the
  scientific method.
- **Industrialization of physics research.** Where loops are cheap and standardized, research runs at scale, driven by
  foundation models. After mathematics, physics will be industrialized piece by piece, wherever verification becomes
  cheap; experiments are typically just the most expensive loops.
- **What remains for physicists.** Give formal work to the machine and pay more attention to reality: relentlessly
  reduce the cost and latency of feedback from Nature, and, guided by human understanding, create new means of probing
  and simulating Nature.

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
