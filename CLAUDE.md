# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A LaTeX manuscript: the NSR (National Science Review) Perspective "Industrialization of Discovery in Physics" by 王磊 (Lei Wang). It is a paper, not software. There are no tests or linters. "Verification" means a clean compile plus checking every factual or bibliographic claim against a primary source.

## Build

```bash
latexmk -pdf main.tex        # pdflatex + bibtex (TeX Live 2020, latexmk 4.67)
latexmk -c                   # clean aux files
```

Check `main.log` for undefined references or citations after each build. Build products and `build.log` are git-ignored. `main.pdf` is tracked, so rebuild it before committing changes to `main.tex`.

## Files

- `main.tex`: single-file manuscript with three numbered sections and no subsections, built on the three key points and following the abstract: 1 The discovery loop (Fig. 1 loop; B/c and verification feedback cost; why mathematics came first; Fig. 2 theory/computation/experiment as nested loops; trust and approximations) → 2 Industrialization of scientific research (definition; theory, computation, experiment; engine, trajectories and outer loop; China geography) → 3 What remains for physicists (Feynman on math vs physics; two tasks: relentlessly reduce the cost and latency of feedback from Nature by shortening loops, create new means of probing and simulating Nature by opening loops, the latter guided mainly by human understanding; evaluation and education; China and the outer loop; close). Cross-references use `\label{sec:…}`/`Section~\ref{…}`, not "below". `\todo{}` (red) marks placeholders (none left in the main text). The author block lists four authors (Wang, Xu, Xiang, Gong) with affiliations verified 2026-12-15.
- `fig_loop.tex`: Fig. 1 (the discovery loop as a minimal TikZ circle with boxes Propose → Execute → Verify → Reflect), input via `\resizebox{0.5\textwidth}`.
- `fig_feedback.tex`: Fig. 2 (verification feedback cost across theory/computation/experiment). It uses the PNG icons in `figures/`.
- `fig_surf.tex`: retired (surfing/climbing figure). Kept on disk but not input.
- `refs.bib`: holds about 50 entries, more than are cited. The extras are dropped citations kept for possible reuse, so don't prune them.
- `NOTES.md`: the running changelog (v0.1 → v0.18+) and open-checks list. Read it first. It records why things were added or removed. Append a new `## v0.N (date)` entry for each substantive revision.

The real version history is in NOTES.md and git.

## Version control

The project uses git with a **public** remote (`github.com/wangleiphy/nsr-perspective-industrialization`, made public 2026-12-13), so everything committed is published. Use commits for history, not `.bak_*` snapshots: those are git-ignored legacy files from before git. Don't delete the existing ones.

## Content rules (from the user's past instructions, recorded in NOTES.md)

- **Citations:** every arXiv entry was checked against its abstract page and every DOI against Crossref. New entries must be verified the same way before they are added (see global CLAUDE.md). If a claim can only be found in secondary sources, leave it out rather than cite it.
- **Deliberately uncited sources:** the 赛先生 interview (source of the math-vs-physics paragraph) and Tim Duignan's X post (source of the approximation-chain idea) are used without citation, per the user's instruction. Don't add them unless asked. No self-citations to the user's own papers (sole exception, at the user's request on 2026-12-16: Xie2022NCT, the JML neural-canonical-transformation paper, as the new-computational-method example in §3), and the personal letters in `../2026API建议/suggestion.md` are not used.
- **Tone:** journal register. The domestic-model discussion is deliberately measured ("currently trail the frontier on research-level tasks"), with no polemical phrasing.
- **Fixed terminology:** the loop stations are always propose → execute → verify → reflect (abstract, caption, text and figure must agree). "Outer loop" means only science ↔ foundation models. "Nature" is capitalized. Write "machine-learning force fields". The key term is "verification feedback cost".
- **Style choices:** no displayed equations (only inline `N~B/c`). Figures are kept minimal, and captions stay short.
- **Time-sensitive claims** (e.g. Riemann hypothesis status, the openai/math manuscript count, now "more than 700" (748 on 2026-12-15)) should be rechecked before submission.

## Source material

The framing comes from the user's talk "Physics at the Dawn of AGI", including its *hidden* slides. Those are only in the Keynote file `~/Library/Mobile Documents/com~apple~Keynote/Documents/AGI-Physics.key`, not in the public PDF. Read them via osascript or the keynote MCP tools. NOTES.md maps slide numbers to sections.

NSR Manuscript Instructions (checked 2026-12-13) limit a Perspective to 1,000 words, <10 references, 1 figure and no section headings. The user decided (2026-12-13) to ignore the word limit and keep numbered sections; the draft is about 3,900 words, 2 figures, 26 references.
