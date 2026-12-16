# Industrialization of Discovery in Physics

![How AI industrializes physics research: theory, computation and experiment as islands of increasing height, with waves of AI capability rising around them](figures/cover.jpg)

*Water level: AI capability. Height of each island: verification feedback cost. Theory (formal checking of derivations),
computation (faster, more faithful simulation), experiment (automation speeds up feedback, new instruments capture new
signals). Foundation models drive the loops of scientific research; Nature gives the final verdict.*

A Perspective for *National Science Review*, by Lei Wang, Yong Xu, Hongjun Xiang and Xingao Gong.

## Key points

- **The AI discovery loop.** An AI foundation model and verifiers form a discovery loop. At its core, this is an
  automated scientific method at work.
- **Industrialization of physics research.** Physics research will be industrialized piece by piece, starting where
  verification is cheap and standardized, so that loops can run at scale.
- **What remains for physicists.** Hand over formal work to the machine and focus on reality. Relentlessly reduce the
  cost and latency of feedback from Nature, and, guided by human understanding, create new means of probing and
  simulating Nature.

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
