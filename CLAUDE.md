# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A LaTeX manuscript: the NSR (National Science Review) Perspective "The industrialization of physics research" by 王磊 (Lei Wang). It is a paper, not software. There are no tests or linters. "Verification" means a clean compile plus checking every factual or bibliographic claim against a primary source.

## Build

```bash
latexmk -pdf main.tex        # pdflatex + bibtex (TeX Live 2020, latexmk 4.67)
latexmk -c                   # clean aux files
```

Check `main.log` for undefined references or citations after each build. Build products and `build.log` are git-ignored. `main.pdf` is tracked, so rebuild it before committing changes to `main.tex`.

## Files

- `main.tex`: single-file manuscript. It uses unnumbered sections (`\section*`): The loop → Feedback cost → One framework for methodological progress → Shortening the loop → Opening new loops → Industrialization (subsections: The engine / Physics is not mathematics / New bottlenecks) → Outlook. There is a "Key points" box after the keywords. `\todo{}` (red) marks placeholders such as affiliation, e-mail, funding and COI. The author block is commented out.
- `fig_loop.tex`: Fig. 1 (the discovery loop as a minimal TikZ circle: propose → act → verify → reflect), input via `\resizebox{0.5\textwidth}`.
- `fig_feedback.tex`: Fig. 2 (verification feedback cost across theory/computation/experiment). It uses the PNG icons in `figures/`.
- `fig_surf.tex`: retired (surfing/climbing figure). Kept on disk but not input.
- `refs.bib`: holds about 50 entries, more than are cited. The extras are dropped citations kept for possible reuse, so don't prune them.
- `NOTES.md`: the running changelog (v0.1 → v0.18+) and open-checks list. Read it first. It records why things were added or removed. Append a new `## v0.N (date)` entry for each substantive revision.

The header comment of `main.tex` (claiming "v0.8" and listing `fig_surf.tex`) is stale. The real version history is in NOTES.md and git.

## Version control

The project uses git with a private remote (`github.com/wangleiphy/nsr-perspective-industrialization`). Use commits for history, not `.bak_*` snapshots: those are git-ignored legacy files from before git. Don't delete the existing ones.

## Content rules (from the user's past instructions, recorded in NOTES.md)

- **Citations:** every arXiv entry was checked against its abstract page and every DOI against Crossref. New entries must be verified the same way before they are added (see global CLAUDE.md). If a claim can only be found in secondary sources, leave it out rather than cite it.
- **Deliberately uncited sources:** the 赛先生 interview (source of the math-vs-physics paragraph) and Tim Duignan's X post (source of the approximation-chain idea) are used without citation, per the user's instruction. Don't add them unless asked. No self-citations to the user's own papers, and the personal letters in `../2026API建议/suggestion.md` are not used.
- **Tone:** journal register. The domestic-model discussion is deliberately measured ("currently trail the frontier on research-level tasks"), with no polemical phrasing.
- **Fixed terminology:** the loop stations are always propose → act → verify → reflect (abstract, caption, text and figure must agree). "Outer loop" means only science ↔ foundation models. "Nature" is capitalized. Write "machine-learning force fields". The key term is "verification feedback cost".
- **Style choices:** no displayed equations (only inline `N~B/c`). Figures are kept minimal, and captions stay short.
- **Time-sensitive claims** (e.g. Riemann hypothesis status, the openai/math manuscript count "roughly 720") should be rechecked before submission.

## Source material

The framing comes from the user's talk "Physics at the Dawn of AGI", including its *hidden* slides. Those are only in the Keynote file `~/Library/Mobile Documents/com~apple~Keynote/Documents/AGI-Physics.key`, not in the public PDF. Read them via osascript or the keynote MCP tools. NOTES.md maps slide numbers to sections.

NSR Perspective length and reference limits have not been verified. Last count: about 3,000 words, 2 figures, 26 references.
