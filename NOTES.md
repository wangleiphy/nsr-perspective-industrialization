# NSR Perspective — "The industrialization of physics research"

Draft v0.1, 2026-11-22. Build: `latexmk -pdf main.tex`.
Files: `main.tex`, `refs.bib`, `fig_feedback.tex` (Fig. 1), `fig_surf.tex` (Fig. 2).

## Source material
- Talk slides: https://wangleiphy.github.io/talks/AGI-Physics.pdf (24 visible slides)
- Keynote including hidden slides: `~/Library/Mobile Documents/com~apple~Keynote/Documents/AGI-Physics.key`
  - Slide 14: feedback-cost axis → Fig. 1
  - Slide 24: surfing vs. climbing → Fig. 2
  - Hidden slides 11–13: the loop (Agent / Science / Discovery; discoveryloop.com; agentic loop vs. scientific loop)
  - Hidden slide 12: "Hints for agentic research" → the "What remains scarce" bullets
  - Hidden slides 183–184: AIMS, Qumus, and autonomous transport / synthesis / RHEED / NV / SPM papers

## Verification status
- All arXiv entries were checked against their arXiv abstract pages: title, authors, date.
- All DOIs were checked against Crossref.
- Web sources were read directly: OpenAI Navier–Stokes post, The Batch on the dispute, openai/math README,
  Nature news on RH (Castelvecchi, 20 Nov 2026), Vakil's blog, QuEra blog, OpenAI/MIT qubit post,
  discoveryloop.com, and J.-G. Liu's blog.

## Please check
1. **openai/math count.** The README now says 721 manuscripts; slide 24 says 722. The text says "roughly 720".
2. **Riemann hypothesis.** The news is two days old and unverified. The text only says "announced" / "claimed".
   Update before submission.
3. **Surfing / climbing.** The terms are yours (slide 24). Liu's blog has the landscape figure and the
   "gold-panning" metaphor but not these words. The caption credits him for the landscape picture only.
4. **v0.4 restructure.** Sections: The loop → Feedback cost (Fig. 1) → Surfing and climbing (Fig. 2) →
   Climbing hard problems → Climbing with new computational approaches → Climbing with new experimental probes → Outlook (v0.5: sections 4–6 framed as climbing).
   "What remains scarce" was merged into the other sections. There are no self-citations.
   The pre-restructure version is in main.tex.bak_20261122_161750.
5. **Dropped citations.** About 30 citations were dropped (e.g. QuEra, OpenAI/MIT qubits, Qumus, transport, SPM,
   ML-Hamiltonian follow-ups, Dharna). They remain in refs.bib if you want any back.
6. **Placeholders.** Affiliation, e-mail, funding, and conflict-of-interest statement are marked with `\todo`.
7. **NSR length and reference limits.** Not verified. The current main text is about 3,100 words, with 2 figures and 19 references. Trim if the journal's Perspective limits are tighter.

## v0.6 (2026-11-22): folded in ../2026API建议/suggestion.md
- New section "The outer loop: science and the models", placed before Outlook. It covers research trajectories as
  training data, the dependence on foreign foundation models, the argument that doing science is how domestic
  models catch up (and that waiting to catch up first gets the causality backwards), and a call to collect research
  trajectories systematically, coordinated by funding agencies, with consent, provenance and credit.
- It cites only refs already in the list (Vibe Calibration's fine-tuning on validated trajectories; Navier–Stokes multi-agent).
- The personal letters at the bottom of suggestion.md were deliberately NOT used.
- Tone was softened for a journal: no "卡脖子"/"令人痛心", and no claim that domestic vendors lack interest in science.

## v0.7 (2026-11-22)
- Acknowledgements: the thank-you sentence was removed; only the `\todo` remains.
- Fig. 1 now uses the original slide icons (figures/icon_{theory,computation,experiment}.png, extracted from slide 10 of
  AGI-Physics.pdf with transparency, downscaled to 600 px). The axis is redrawn in TikZ in the same style.
  Caption content moved into the figure: what one feedback cycle is per mode, the N~B/c wedge, and the two leftward pushes.
  The caption is now shorter and ends with "Icons from the author's slides."

## v0.8 (2026-11-22): loop framework, surfing/climbing removed
- Structure: The loop → Feedback cost (Fig. 1) → One framework for methodological progress (rate ~ Σ_v B_v/c_v) →
  Shortening the loop (math at scale; MLFF/DeepH as reward functions, Eq. 3; agents at instruments; reward-hacking caveat)
  → Opening new loops (formalization; large speed-ups and new algorithms as new rewards; new apparatus/AIMS;
  measurement vs inference) → Industrialization (evaluation and understanding bottlenecks) → The outer loop → Outlook.
- Algorithm development by AI (AlphaEvolve, autoresearch) is treated as a fast loop that produces tools for other loops.
- Fig. 2 (surfing/climbing) was removed; fig_surf.tex is kept on disk but no longer input. Fig. 1 gained two rows:
  "shorten existing loops (lower c)" and "open new loops (new verifiable signals)".
- Note: item 3 above (surfing/climbing attribution) no longer applies.
- Still 19 references; about 2,900 words; 8 pages.

## v0.9 (2026-11-22)
- Fig. 1 decluttered: the wedge label, the arrow rows and the new-loops row were removed; the caption now explains the
  wedge (N~B/c) and both levers.
- The token-space equation was removed. The loop section now just says: frozen LLM parameters, with an outer optimization
  loop rewriting the context (examples: autoresearch, AlphaEvolve, 10^4-agent Navier–Stokes).
- Autonomous laboratories now appear in context: abstract; nested loops ("make this nesting literal"); shortening
  the experimental loop (Burger 2020, A-Lab, AMASE closed experiment–theory cycle); industrialization ("factories");
  Outlook (design for agentic access). Burger2020Robot and Liang2025AMASE were re-added → 21 references.

## v0.10 (2026-11-22)
- RH status updated: the 21 Nov 2026 Lean/Mathlib joint statement certifies the statement and the proof
  (17M-line Lean library). New ref LeanRH2026. "Claimed" wording removed.
- New math-vs-physics paragraph in Industrialization. Physics' verifier is Nature (expensive, noisy, scales with hardware);
  uncontrolled approximations; no shared library; physical insight is part of the verifier; physics will be industrialized
  piecewise; math becomes more experimental while physics must acquire machine-checkable verifiers.
- Sourced from the 赛先生 interview (https://mp.weixin.qq.com/s/iZUP4HJoeV1ipCTwlg1ZdA), but deliberately not cited
  or named, per the user's instruction.

## v0.11 (2026-11-22)
- In the math-vs-physics paragraph, "uncontrolled approximations" became a chain of verifiers: Schrödinger equation
  → CCSD(T) → DFT → MLIPs → coarse-grained models, each cheaper and less accurate and checked against the rung below.
  Industrializing means automating the checks between rungs. The chain breaks for strong correlation, where only Nature arbitrates.
- The idea follows a post by Tim Duignan (X, Nov 2026, shared as a screenshot); not cited. Add a citation if desired.

## v0.12 (2026-11-22)
- Approximation chain now starts with many-body wavefunction methods (before coupled-cluster theory).
- New "exact results" paragraph in "Opening new loops", reflecting the poem's attitude ("we already knew" is a
  misreading). It covers the AI-produced Haldane-gap proof (verified and formalized: Lu, arXiv:2611.11049) and the 2D area
  law (Lean formalization: AxiomMath/AreaLaw2D, openai/math family 265). Two new refs → 24.
- The poem's other items were NOT included. Matrix multiplication ω ≤ 9/4 and spontaneous magnetization of the 3D
  quantum Heisenberg ferromagnet were found only via secondary sources and could not be verified.
- Now under git; local .bak_* snapshots are git-ignored.

## v0.13 (2026-11-22): engine + loop figure
- New Fig. 1 (fig_loop.tex): the discovery loop, an original TikZ design informed by hidden slides 11/13/179/181
  (agent loop, scientific method, agentic-loop pseudocode, qubit calibration loop). It shows a frozen foundation model at
  the centre; the stations Propose → Act → Observe → Verify → Revise; the feedback environment (proof checker / simulation
  / Nature with cost per lap); and the dashed outer loop (verified trajectories → training → stronger models).
  The feedback-cost figure is now Fig. 2.
- "The outer loop" section was merged into Industrialization as the subsection "The engine: foundation models for
  science". It opens with: the model sets the ceiling of every loop, there is a capability threshold
  (Wainrib et al.), and whoever has the best science models sets the throughput.
- Wording on domestic models sharpened: they "currently trail the frontier on research-level tasks", and their
  developers "have so far not made fundamental science a primary target".
- Industrialization now has three subsections: The engine; Physics is not mathematics; New bottlenecks.
- The loop section flags that "intelligent enough" is the crux; the abstract names the engine.

## v0.14 (2026-11-22)
- Fig. 1 redrawn minimally, in the style of the DMFT self-consistency-loop diagrams: one circle with four boxes
  (Foundation model: propose → Act → Verification: proof checker / simulation / Nature → Context: revise),
  "discovery loop / cost per lap c" in the centre, and a dashed outer arc (research trajectories → training).
  No icons. Shorter caption; the figure is set at 0.62 textwidth.

## v0.15 (2026-11-22): polish for consistency
- Fig. 1: the outer-loop arc and its label were removed, the circle arrows thickened, and the figure set at 0.5 textwidth.
- Consistent loop vocabulary: propose → act → verify → revise (abstract, caption, text, figure).
- "Outer loop" is now used only for science ↔ foundation models. The agent's own search is "the loop around it", and the
  nested-loops paragraph says "experimental loop".
- "Nature" is capitalized throughout. "Machine-learning force fields" is used throughout.
- Fig. 2 caption retitled "Verification feedback cost across theory, computation and experiment" (no clash with Fig. 1).
- Abstract rewritten. It now also mentions the engine and the physics-vs-mathematics point. Keywords updated.

## v0.16 (2026-11-22)
- Fig. 1: "Context / revise" became "Reflect / update skills, memory". The loop now reads propose → act → verify → reflect
  (abstract and caption updated).
- Fig. 2: the N~B/c wedge and its label were removed; the caption was updated.
- Equations: there are no displayed equations now. The rate-sum became a sentence. The inverse-design free-energy
  objective is described in words. Only inline N~B/c remains in the loop section.
- New citations: Zhong et al. npj Comput. Mater. 9, 182 (2023) (HamGNN; arXiv:2210.16190, Oct 2022), the earliest
  electronic-Hamiltonian paper from Hongjun Xiang's group, cited next to DeepH (Li et al. 2022; arXiv Apr 2021), the earliest from Yong Xu's group.
  Alpöge's announcement note http://alpo.ge/remark.pdf (untitled, 20 Nov 2026) is cited for RH.
- Removed duplicated month fields in web refs that already carry a full date in note. → 26 refs.

## v0.17 (2026-11-23)
- The opening now argues: progress in mathematics = two ingredients (a capable foundation model + the agentic loop);
  the agentic loop IS the scientific loop, mapped station by station (propose = hypothesize, act = compute/experiment,
  verify = compare with expectation, reflect = revise understanding), "not an analogy".
- Abstract opening and Fig. 1 caption title ("The agentic loop is the scientific loop") were changed to match.
- Added one sentence on why mathematics moved first: both ingredients are strongest there. The claim that frontier
  models are trained heavily on mathematical reasoning is uncited.

## v0.18 (2026-11-26)
- Added a "Key points" box after the keywords: (1) the loop: the agentic loop is the scientific loop;
  (2) verification feedback cost: it decides how fast AI transforms a field; physics, too, can be
  industrialized by relentlessly driving this cost down. The body text is unchanged.

## v0.19 (2026-12-13): three key points; bits-to-atoms spine
- Checked against the annotated PDF (`Main-noted.pdf`): the only substantive change it carried
  was already in the local abstract edit — the two ingredients are now a foundation model and a
  reliable verifier (not "a model and a loop"), and the subtitle was dropped. Margin notes of the
  coauthor asked "why?" at "with frozen parameters" (Fig. 1 caption) and "?"/"?!" at "the scientific
  method under another name".
- The loop: the frozen-parameters/frozen-parameters material is compressed to "the model proposes;
  the loop remembers", dropped from the Fig. 1 caption, and "the scientific method under another
  name" is now "a familiar step of the scientific method".
- The paper is now organized around the three key points (also the three bullets in the box):
  (1) the loop; (2) verification feedback cost; (3) from bits to atoms.
- Structure: The loop → Verification feedback cost → Shortening and opening loops → From bits to
  atoms (Mathematics / Computation / Experiment) → Why physics is not mathematics →
  Industrialization (The engine / New bottlenecks) → Outlook.
- The old "Shortening the loop" and "Opening new loops" sections, each of which walked through
  theory/computation/experiment, are merged into one section organized by world, so each world now
  carries both levers once. "Physics is not mathematics" is promoted from a subsection of
  Industrialization to its own section: it is the bridge from atoms to industrialization.
- Removed cross-section duplication: "mathematics went first" (was in three places), "the model sets
  the ceiling" (was in two).
- Deliberately not addressed: the exact results paragraph on Haldane gap / area law now sits under
  "Mathematics", which is where formalization belongs, but it is the one place where physics appears
  inside the bits section. If it reads as a detour, the alternative is to move it into
  "Why physics is not mathematics".

## v0.20 (2026-12-13)
- The Haldane-gap / area-law paragraph moved out of "Mathematics" into "Why physics is not
  mathematics", together with the formalization paragraph. Reason (user): these are mathematical
  physics results that physicists already know from physics arguments, so they belong with
  "physics must acquire machine-checkable verifiers", not with the mathematics section.
  The lead sentence is now "The first steps are already under way in mathematical physics, where
  statements are close to theorems." Mathematics ends with one sentence pointing forward.
- Fig. 1: Verification is now at the top and the Foundation model at the bottom (user request), the
  circulation is clockwise, and the model box reads "reason, propose". The references to "the top of
  Fig. 1" in the text became "the bottom".
- Fig. 1 caption: "reasons and proposes a candidate". The frozen-parameter phrase has been gone since
  v0.19, so nothing there needed changing.

## v0.20 addendum
- Abstract opening rewritten: "The most conspicuous progress that AI has made in research so far
  has come in mathematics." Replaces "Recent progress in mathematics rests on...", which named no
  agent.

## v0.21 (2026-12-13): proofread pass
- Abstract opening (user's rewrite): "Recent advances in AI for mathematics rest on two ingredients";
  typo "mathmatics" corrected, "advances ... rests" agreement fixed. The clause "which is why
  mathematics moved first" became "and mathematics came first because its verifier, a proof checker,
  runs entirely in bits", so the abstract states the reason instead of asserting the ordering.
- Key point 2 was redundant ("sets its pace and decides how fast ... transforms"); now just the
  latter.
- "Mathematics moved first because both ingredients are at their strongest there" (in the Mathematics
  subsection) no longer repeats the abstract: it now opens from the verifier ("already fast and
  exact") and then names the second ingredient.
- "organized the way manufacturing was organized" -> "organized the way manufacturing was by".

## v0.21 fix (2026-12-13)
- The abstract's two ingredients are again "foundation models" + "a reliable verifier"; the agentic
  loop is the mechanism that puts the two to work, not itself an ingredient. (An earlier draft of
  v0.21 had replaced the verifier with the loop, which left "its verifier" without an antecedent.)

## v0.22 (2026-12-13): de-AI pass and regression check
- Removed the only em dashes in the manuscript (they were in the abstract's apposition).
- Abstract: separated the definition of the verification feedback cost from the claim about it (the two
  adjacent sentences both repeated "the cost of closing the loop"); "Physics" capitalized in
  "This Perspective argues".
- Regression fixed: the loop section still said "a point I return to below" about the model setting the
  ceiling of every loop, but the engine subsection no longer made that point (it was cut during the
  v0.19 de-duplication). The claim is back in the engine subsection, phrased with its reason.
- "The model proposes; the loop remembers" became "the model proposes; the verifier judges. What makes
  the pair productive is the loop around them, which carries the memory", to match the abstract's
  two ingredients (model + verifier).
- Dropped "and so open new loops" from the abstract and stated the new-loop clause explicitly.

## v0.23 (2026-12-13)
- Title changed to "Industrializing the Discovery in Physics" (coauthor suggestion).
- Format check against the NSR Manuscript Instructions: the Perspective type is 1000 words, <10 refs,
  1 figure, and no section headings. The current draft is 3,889 words, 26 refs, 2 figures and 12
  headings, so the section structure question is downstream of an article-type decision.

## v0.24 (2026-12-13): numbered, hierarchical sections
- Title (final, per user): "Industrializing the Discovery of New Physics".
- User decision: ignore NSR's 1,000-word Perspective limit for now; merge sections by logic and number
  them (1.1, 1.2, ...). Structure follows the three key points:
  1 The loop (1.1 The agentic loop is the scientific loop; 1.2 Verification feedback cost;
  1.3 Shortening and opening loops) → 2 From bits to atoms (2.1 Mathematics; 2.2 Computation;
  2.3 Experiment; 2.4 Why physics is not mathematics) → 3 Industrialization (3.1 The engine;
  3.2 New bottlenecks) → 4 Outlook. 12 headings at one level → 4 sections + 10 subsections.
- "Why physics is not mathematics" became 2.4: it concludes the bits-to-atoms argument.
- Forward references ("below") are now numbered cross-references (Section 2.4, Section 3.1).
  "The rest of this Perspective follows the cost axis" → "This section follows ...".
- Fig. 1 caption title shortened to "The discovery loop" so it no longer repeats heading 1.1.

## v0.25 (2026-12-15): abstract rewrite and simplification pass
- Abstract rewritten in the coauthor's order: two ingredients → loop = scientific loop → verification feedback cost
  → math first (proof checker, bits) → physics harder (Nature as verifier) → two kinds of progress → industrialization
  → trajectories feed foundation models → physicists define the loops. "Physics" is now named explicitly; "impossible to
  multiply with more compute" weakened to "not easily scaled up with compute"; "methodological progress" replaced by
  "new tools for physics research, whether built by humans or by AI". The "who builds that engine" clause was dropped.
- Repetition removed: "model sets the ceiling" kept only in §3.1 (forward ref from §1.1 dropped); the "define loops
  rather than run them" skills list cut from the end of §3.2 (said in §4); §1.1 no longer restates the two ingredients.
- N~B/c paragraph moved from §1.1 to open §1.2 (Verification feedback cost), together with Fig. 2.
- Cut: Bayesian prior/likelihood sentence (§1.2), variational free-energy and LLM-recipe analogy (§2.2), Karpathy/AlphaEvolve
  range sentence (§1.1), "not three separate topics" (§1.3, compressed), "no common library" sentence and duplicate
  chiasmus (§2.4), agent/deterministic-code division of labour (§2.3), Navier–Stokes multi-agent opportunity (§3.1).
- Moved: Vakil GRH anecdote §2.1 → §3.2 (evaluation bottleneck); reward-hacking caveat §2.3 → §2.4 (approximation chain);
  consent/provenance/credit for trajectories §3.1 → §4 policy list.
- §2.4 split into paragraphs; §3.1 geography + catch-up + trajectory-collection paragraphs merged into one.
- Body ~3,760 → ~3,350 words (incl. figure environments). Clean build, no undefined refs.

## v0.26 (2026-12-15): co-authors, acknowledgement, multi-agent de-emphasis
- Authors: Lei Wang (IOP CAS), Yong Xu (Tsinghua), Hongjun Xiang and Xingao Gong (Fudan). Affiliation strings taken verbatim
  from primary sources: Xu from arXiv:2601.02938 (DeepH-pack, Jan 2026); Xiang and Gong from arXiv:2504.19586 (both list the
  same Fudan affiliation). Gong's term as GTIIT president ended July 2026 (thepaper.cn), so only Fudan is listed.
  Wang: IOP CAS, Beijing 100190 (CV.tex). Corresponding author and COI statement removed (v0.28, per user).
- Acknowledgement: 463rd NSFC Shuangqing Forum "AI时代的物理学" (Shanghai; NSFC page dated 2026-10-30). English title
  "Physics in the Age of AI" is our translation. Funding statement removed from the TODO; add if required.
- "I" → "we"; Fig. 2 caption "author's slides" → "a talk by L.W.".
- Multi-agent de-emphasis: dropped the "10,000 concurrent agents" quote (§1 intro), "thousands of agents in parallel" (§2.1),
  "ten thousand agents" → "ten thousand proofs" (§2.4), "thousands of agents" → "thousands of loops running at once" (§3).

## v0.27 (2026-12-15): flattened to five sections
- Subsections removed. Body follows the abstract's argument: 1 The discovery loop → 2 Verification feedback cost →
  3 Shortening and opening loops → 4 Industrialization → 5 What remains for physicists. All \ref{sec:…} forward
  references are gone.
- Moves: objective/closing-frequency sentences → end of §1 (bridge to §2); nested loops placed right after the
  three-mode description; math paragraph (proof assistant as referee) → §2; "why physics is not mathematics" → end of §2,
  ending on "physics must acquire cheaper, machine-checkable verifiers", which opens §3; formalization/Haldane → §3 as the
  theory lever; AlphaEvolve/autoresearch → start of the §3 computation paragraph; piecewise-industrialization sentences →
  §4; "New bottlenecks" + "Outlook" merged into §5.
- Small trims: "the lesson is that an agent works ... through its acceptance criteria" (redundant with the next sentence),
  "It supplies a reference against which candidate answers can be scored for the first time".
- Key points: bits-to-atoms folded into the cost point; third point is now Industrialization.

## v0.28 (2026-12-15)
- Removed the corresponding-author line and the Conflict of interest section, per user.

## v0.29 (2026-12-15): reference audit
Every cited entry re-checked against a primary source (arXiv API, Crossref, or the web page itself) for metadata AND for
whether it supports the sentence that cites it.
- Rendering: unsrtnat ignores `eprint`, so arXiv entries printed no identifier. Added
  `howpublished = {\href{https://arxiv.org/abs/ID}{arXiv:ID}}` to all nine arXiv @misc entries; `\doi` redefined in the
  preamble so DOIs are clickable.
- Metadata fixes: Castelvecchi → Nature 660, 13–14 (Crossref); LeanRH author → "Lean FRO and Mathlib Initiative" (the
  joint statement's signatories); Liu2026Gold → page carries no byline, so attributed to the "It from Computing group,
  HKUST(Guangzhou)", dated 7 Aug 2026; HamGNN's stale arXiv note dropped (arXiv title differs from the journal title).
- Claim fixes:
  - openai/math README now says 748 manuscripts / ~4,000 problems → "more than 700".
  - Navier–Stokes: the Lean formalization took a further 17 h → "in about 88 hours and then formalized in Lean".
  - "proof assistant as referee for every lemma" cited Nature news, which never mentions Lean → reworded, now cites
    OpenAI2026NS + LeanRH2026.
  - Riemann "extremely complicated, long time to digest" was not supported by the Nature text we could read → replaced by
    Alpöge's own words ("incredibly long", presented "before having mastered" its mathematics), citing Alpoge2026Remark.
  - Haldane/area law: AreaLaw2D was produced by agent tooling directed by humans, so "human researchers ... formalized
    both" was wrong → "Both have since been formalized in Lean, and human researchers have checked and digested the
    Haldane-gap proof".
  - Summer school: the blog does not say "open problems in quantum many-body physics" or "within days" → reworded to
    what it says (experts reviewing late into the night could not reliably pick the best of 84 submissions).
- Removed citations (entries kept in refs.bib): DiscoveryLoop (a company homepage; the term needs no citation) and
  Vakil2026GRH (a hurried blog announcement of a third party's unchecked GRH proof; the sentence was a tangent to the
  evaluation-bottleneck point). 24 references remain.
- Not changed but noted: DeepH (Xu) and HamGNN (Xiang, Gong) are now co-author self-citations; they are the canonical
  references for deep-learning Hamiltonians, so they stay.
