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

## v0.30 (2026-12-15): clarity pass, per user
User feedback: too many unclear referents ("its theory", "the two", "put them into the loop"); claims made before the
thing is explained (e.g. "agentic loop is the scientific loop" stated before the loop was described); fragmented
sentences. Kept the user's own edits ("the proposed solution(s)", "AI agent", the "two ingredients" sentence moved after
the opening examples, "not immutable to the wave" → "not immune to this wave").
- Rule applied throughout: name the noun instead of it/its/they/the two; define before claiming; one point per
  paragraph, topic sentence first.
- Abstract: the loop is spelled out (model proposes, tool acts, verifier checks, agent reflects) before it is equated
  with the scientific method; "Its theory, computation and experiment" → "Theoretical, computational and experimental
  physics verify their results at increasing cost"; new tools "lower this cost in two ways".
- §1: two ingredients → what an agent is → the four stations with examples → each station is a step of the scientific
  method → therefore the agentic loop is the scientific loop → "discovery loop". Memory paragraph rewritten to say
  what improves (the loop, via the context) and why.
- §2: c is now formally named the verification feedback cost where B/c is introduced. The "rewards in bits / agreement
  with Nature" sentence moved from the nested-loops paragraph to the verifier paragraph where it belongs. Amdahl
  sentence now says which stage is slowest. Approximation-chain paragraph opens with what the chain is for.
- §3–§5: referents made explicit; Haldane paragraph split into evidence and its meaning; learned-models-as-rewards
  split from the amortization paragraph; no content, numbers or citations changed.
- User edits (v0.30b): "proposing research-level ideas widely", "judge them quickly", "The agentic loop is what
  combines the two ingredients"; "second new bottleneck" → "second bottleneck". Because the user's edit removed the
  sentence defining "agent", the next sentence now reads "In this loop, an AI agent, that is, a language model equipped
  with tools, memory and feedback, works in four steps (Fig. 1)".
- Added ReAct (Yao et al., arXiv:2210.03629; authors/title checked on the arXiv API, v3 comment says ICLR camera-ready;
  the ICLR year could not be confirmed from a primary source because OpenReview/DBLP block scripted access, so it is
  cited as arXiv). Cited where the agentic loop is introduced. 25 references.

## v0.31 (2026-12-15): four sections, per user
User commented out the "Verification feedback cost" heading (its content now ends §1) and renamed §3 to
"Industrialization of scientific research". Per user, "Shortening and opening loops" is no longer a section; it is
now a point inside "What remains for physicists". Structure: 1 The discovery loop → 2 Industrialization of scientific
research → 3 What remains for physicists (evaluation, understanding, define loops → tools that shorten/open loops:
theory, computation, experiment, apparatus → practical choices → close).
- Bridge: "Physicists pose problems worth solving, build verifiers worth trusting, and understand the answers.
  Physicists also build the tools that make loops cheaper or create new ones." then "These tools, whether a new
  algorithm, ... act on verification feedback cost in one of two ways."
- Fixed references broken by the move: §1 no longer says "the subject of the next section"; §2 says "every loop that
  is made cheaper, or newly created" (shorten/open not yet defined there); "These priorities translate" → "Defining
  loops in this sense translates".
- Open: the abstract still presents the tools before industrialization; the body now does the reverse.

## v0.32 (2026-12-15): tighter §3, abstract in paper order, per user
- §3 "What remains for physicists": nine paragraphs → six, each one point: (1) new bottlenecks (evaluation and
  understanding merged); (2) what physicists do: define loops, and build tools that shorten or open them (the
  "sum over verifiers" sentence replaced by "Shortening a loop buys more laps from the same budget; opening a loop adds a
  verifier that was not there before"); (3) theory (two Haldane paragraphs → one; the area-law "tensor networks knew it"
  aside dropped); (4) computation (amortization and reward-function paragraphs merged); (5) experiment (autonomous labs,
  qubit skills, AIMS and the measurement/inference discipline merged; "task-specific automation so far" dropped);
  (6) practical choices, now holding the B/c turnaround sentence (week → day ≈ 7× budget) next to the facility
  recommendation it supports; then the closing paragraph. No citations dropped (25).
- Abstract reordered to follow the paper: math and the two ingredients → discovery loop and verification feedback cost
  → physics is harder → industrialization (engine: foundation models; data: trajectories) → what remains for physicists
  (pose problems, build verifiers and the tools that shorten or open loops, understand answers). Tool examples (force
  fields, autonomous labs, formalisms, apparatus) removed from the abstract; they are in §3.
- Key points: fourth bullet "What remains for physicists" added; tools moved out of the Industrialization bullet.
- Word count: abstract ≈235, §3 ≈1,130 (was ≈1,600), body ≈3,000.

## v0.33 (2026-12-15): §3 = three tasks, per user
User: no "new bottleneck" framing; §3 should follow naturally from industrialization as (1) accelerate feedback,
(2) new means of exploration, (3) understanding. Theory/computation/experiment are not "what physicists do"; they belong
where the loop or industrialization is discussed. Abstract may keep the tool examples.
- §2 "Industrialization of scientific research": definition paragraph now ends "it takes a different form in theory,
  computation and experiment", followed by one paragraph each (theory: formal verification, Haldane/area law;
  computation: amortized verifiers, force fields, DeepH/HamGNN, learned models as rewards; experiment: autonomous labs,
  qubit skills with acceptance criteria, "islands" sentence). Then engine, outer loop, geography. The trajectory
  consent/provenance/credit clause moved into the geography paragraph's "concrete first step".
- §3 "What remains for physicists": intro (define, not run, loops; posing problems is the central act; three tasks) →
  (1) accelerate feedback = shorten loops (B/c turnaround argument, facility and investment recommendations) →
  (2) new means of exploration = open loops (force field beyond first-principles scales, AIMS, measurement vs inference,
  value new algorithms/apparatus for the signals they create) → (3) understand the answers (Riemann/Alpöge, Krenn,
  summer-school evaluation, education, "Thinking can be outsourced; understanding cannot.") → closing.
- Abstract ends with the three tasks, with the tool examples restored for (1) and (2). Key point 4 matches.
- Words: abstract ≈270, §1 ≈1,260, §2 ≈1,100, §3 ≈650.

## v0.34 (2026-12-15): three sections built on three key points, per user
User: key points 4 → 3, and the whole paper and abstract follow them: (1) The discovery loop, (2) Industrialization
of scientific research, (3) Much remains for physicists. Smooth the logic, no back-and-forth, figures in the right
place, cut side details ruthlessly, keep the China-model paragraph and the math-vs-physics comparison.
- Key points: three bullets, matching the three section titles. User's "The discovery loop" wording kept.
- Abstract: same three-part order; industrialization sentence now includes parallel/at scale, the engine, and the
  trajectories; "Physics will be industrialized piece by piece, in the order of verification feedback cost"; then
  "Much remains for physicists" + three tasks with tool examples.
- §1 The discovery loop: events → Fig. 1 → two ingredients, the loop, = scientific loop (memory/skills folded into the
  reflect step; the separate memory paragraph deleted) → B/c and verification feedback cost → why mathematics came first
  (math vs physics verifiers merged into one paragraph) → Fig. 2 → theory/computation/experiment as nested loops at
  increasing cost (Amdahl) → trust: approximation chain + strongly correlated + "physics must acquire cheaper,
  machine-checkable verifiers" (two paragraphs merged), which hands over to §2.
- §2 Industrialization: definition + piecewise in order of cost → theory → computation (the surrogate-exploitation
  caveat moved here from §1, one sentence) → experiment (autonomous labs as factories moved here from the definition
  paragraph) → engine + trajectories + outer loop merged into one paragraph → geography (kept in full).
- §3 renamed "Much remains for physicists"; opening no longer asks "what is left?".
- Deleted as side details: shuffled-feedback control (Wainrib still cited for the capability threshold), "scarcity
  inversion" phrase (DeBardeleben still cited), AlphaEvolve/autoresearch program-search sentence, Isogawa
  measurement-vs-inference sentence, autonomous-lab nesting example in §1, the "Haldane was right in 1983" shrug,
  "Agents have so far learned from rewards in bits" sentence, the summary list of the approximation chain beyond DFT/MLFF.
  Uncited but kept in refs.bib: Novikov2025AlphaEvolve, Karpathy2026Autoresearch, Isogawa2026NV. 22 references cited.
- Words: abstract ≈275, §1 ≈880, §2 ≈1,010, §3 ≈600, body ≈2,500 (was ≈3,000). Figures float onto the page of their
  first reference (Fig. 1 p2, Fig. 2 p3).
- v0.34b, per user ("bits to atoms" is important): restored explicitly in three places. §1 Fig. 2 paragraph: theory,
  computation and experiment close loops at increasing cost, "moving from bits to atoms". §1 math-vs-physics paragraph:
  restored "Agents have so far learned mostly from rewards that live in bits ... Agreement with Nature, a reward that
  lives in atoms, is far more demanding." §2: physics industrialized "in the order of verification feedback cost ...,
  from bits to atoms". Abstract ("entirely in bits"), key point 1 and the closing paragraph already carried it.
  Abstract: "Physics will be industrialized piece by piece, in the order of verification feedback cost, from bits to atoms."

## v0.35 (2026-12-15): Nature at the centre of §3, per user's key-point edits
User rewrote the key points: (1) the agentic loop = foundation model + verifiers = the scientific method;
(2) industrialization "after math, from theory to computation and then to experiment", driven by AI foundation models;
(3) §3 renamed back to "What remains for physicists", with the three tasks framed around Nature: accelerate and reduce
the cost of feedback from Nature, create new means to probe Nature, understand Nature.
- Key points: user's content kept, grammar polished. README key points synced.
- Abstract: "After mathematics, physics research will be industrialized from theory to computation and then to
  experiment, in the order of verification feedback cost, from bits to atoms. What remains for physicists centres on
  Nature." Tool examples now sorted by how they reach Nature: directly (autonomous labs, instrument agents) or through
  faithful simulations (MLFFs); "new apparatus, algorithms and formalisms" probe Nature; "understand Nature".
- §2: "After mathematics, physics will be industrialized piece by piece ...: first theory, then computation, then
  experiment, moving from bits to atoms."
- §3: intro "three tasks, and all three concern Nature"; task 1 separates shortening the path to Nature (instruments)
  from shortening the simulations that stand in for it; task 2 "new means of probing Nature"; task 3 "understand
  Nature, which is the reason for running the loops at all", plus a link back to §1 (physical insight is part of the
  verifier). Closing: "Reducing the cost of feedback from Nature, finding new ways to probe it, and understanding what
  it tells us have always been the business of physicists."

## v0.36 (2026-12-15): read-through for logic, citations and paragraphing
- Paragraphing: §1 "why mathematics came first" and "physics is harder: Nature as verifier, bits vs atoms" were one
  paragraph with two points → split; the new paragraph opens "Physics is harder." §3 task 3 split: understanding
  Nature (Riemann/Alpöge, Krenn, link to §1) | what evaluation and education now require (summer school, education,
  closing aphorism).
- Repetition: §3 no longer repeats §1's "physical insight tells a meaningful number from an artefact" sentence
  verbatim; it points to Section~\ref{sec:loop} (label added to §1).
- Referent: "Its throughput grows with hardware" → "The throughput of experiments grows with hardware".
- Citations: removed the second \cite{OpenAI2026NS,LeanRH2026} in the math paragraph (same facts cited in the opening
  paragraph three paragraphs earlier). All 22 cited entries reviewed for necessity; none else removed (see reply).
- v0.36b, per user: no strict sequence. "Experiments have no fundamental difference from theory and computation; they
  are just typically more expensive." Abstract, key point 2, README, §1 Fig. 2 paragraph ("typically ... at increasing
  cost") and §2 ("Theory, computation and experiment do not differ in kind: an experimental loop is a discovery loop
  like any other, only typically more expensive, because it moves atoms rather than bits. What differs is how the cost
  is brought down.") rewritten; "first theory, then computation, then experiment" removed everywhere.

## v0.37 (2026-12-15): general remarks open §3, per user ("a crucial message of the article")
- New first paragraph of §3: mathematics vs physics (formal world settled by proof vs real world settled by Nature);
  much of physicists' daily work is formal (derivations, approximations, code); give the formal parts to the machine
  and pay more attention to reality (which questions, which models capture the real system, agreement with
  measurement); the task of physics in the age of AI is to carry the impact of automated intelligence from bits to
  atoms. The loop-specific paragraph follows ("The loop picture makes this concrete.").
- Abstract: "Physicists can give formal work to the machine, pay more attention to reality, and carry the impact of
  automated intelligence from bits to atoms." Key point 3 and README: "Give formal work to the machine and attend to
  reality: ...".
- v0.37b, per user: the "daily work of physicists is formal" sentence was too narrow (theorists only). Rewritten: every
  branch has formal parts (derivations in theory, code in computation, instrument control and data analysis in
  experiment). Paragraph now opens "The difference between mathematics and physics has become more pressing than
  ever" and cites Feynman, The Character of Physical Law (BBC 1965; Messenger Lectures, Cornell, Nov 1964), ch. 2 "The
  Relation of Mathematics to Physics". Both quotations ("Physics is not mathematics, and mathematics is not physics.
  One helps the other." and "into the blocks of copper and glass") checked verbatim against the MIT Press paperback text
  (pp. 55–56); publisher/year from the book's copyright page. 23 references.

## v0.38 (2026-12-15): abstract re-polished, per user ("grew hard to follow")
- Kept the user's edits ("not only by the intelligence of the model but also by the cost of verification"; "this wave
  of AI industrialization", typo fixed). Rewritten in three short paragraphs matching the three key points:
  (1) two ingredients → discovery loop = scientific method → cost of verification → math first, physics harder,
  Nature as verifier; (2) industrialization; physics piece by piece; theory/computation/experiment differ in cost, not
  kind; (3) where physicists stand (formal work to the machine, attend to reality, bits → atoms), then the three tasks.
- Dropped from the abstract (still in the body): the step-by-step description of the loop, the research-trajectory
  clause, the repeated "theory, computation, experiment verify at increasing cost" sentence.
- Machine-learning force fields AND Hamiltonians are named again in the abstract; they are also named in §3 task 1
  ("a cheaper surrogate, such as a machine-learning force field or Hamiltonian"). §2 still cites DeePMD, MACE-MP,
  DeepH, HamGNN.
- ≈255 words (was ≈330).
- v0.38b, per user: "because a verified result is not yet an understood one" was a weak reason for understanding.
  Understanding feeds the other two tasks. Abstract now ends "because understanding is what makes the next loop faster
  and suggests the next probe." §3 task 3 now opens with that argument (knowing which approximation to trust → cheaper
  verifier, linked to §1; knowing what to measure or compute next → new probe), then "Without understanding, loops only
  produce results", then the Riemann/Krenn evidence.

## v0.39 (2026-12-15): new ending, consistency and adversarial readability pass, per user
- Ending rewritten (old one repeated bits→atoms and the three tasks): industrial-revolution analogy (deciding what to
  make and why matters more, not less) → machines will run more loops than any community of physicists → the measure
  is how much more of Nature we understand, not how many results → keeps the last line (the loop vs the reason for
  running it).
- Feynman: the user's edit put our paraphrase inside Feynman's quotation marks and shortened "Messenger Lectures" to
  "Lectures" (ambiguous with The Feynman Lectures on Physics). Restored: quotation marks enclose only verbatim text
  ("Physics is not mathematics ... connection of words with the real world." and "into the blocks of copper and
  glass"), checked against the book text.
- Consistency: "AI foundation models" → "foundation models for science" (key point 2, README); American spelling
  (judgment, artifact); "Deep-learning Hamiltonians" → "Machine-learning Hamiltonians" to match the abstract and §3;
  MLFFs as foundation models → "universal force fields" (avoids a second sense of "foundation model").
- Readability (from an independent adversarial review; applied the clear wins): Lean glossed at first use; "Physics is
  harder" → "harder to verify" (it followed "proving RH is far harder than calibrating a qubit"); trust paragraph
  opens "Physics is also far from mathematics in how much a verdict can be trusted, even in theory"; approximation
  chain sentence clarified; long sentences split (Riemann/Lean, Haldane/area law, trajectory collection); referents
  fixed ("such a loop ... it" → "AI proof loops ... they"; "these islands" → "these standardized loops"; "the
  qubit-calibration example of Section 1"; "the author of the proof" → "the mathematician who found the proof");
  geography: "flow out" → "go to the model providers along with the queries", causality sentence now states the
  claim; "manuscripts distilled from" → "produced from"; task 2 says when an MLFF shortens a loop and when it opens one.
- Review points not applied: re-adding "verification feedback cost" to the abstract (user removed it), renaming the
  user's key-point wording, adding outer loop/education to the abstract (length), AIMS "survived longer" detail (would
  need re-checking the source before changing).
- v0.39b, per user (the "Much frontier research with agents, in China as elsewhere, ..." sentence is a typical long,
  unclear sentence): geography paragraph rewritten in short sentences with explicit subjects (strongest models are
  used because capability gaps are decisive → in China these are mostly models developed outside China → domestic
  models trail and their developers have not targeted science → Chinese physicists rely on models they neither control
  nor shape → trajectories go to the providers → causality runs the other way → why → first step → close). The
  "base layer of physics in the age of AI" phrase dropped. Then a sweep of every sentence ≥32 words; split the ones
  that were hard to parse (NS/Lean gloss, MLFF growth, reward functions, task-2 shorten/open, understanding/insight,
  Riemann, summer school, outer loop). Remaining long sentences are parallel lists (scientific-method mapping,
  nested loops, three things physicists attend to).

## v0.40 (2026-12-15): hidden experimental outcomes as verifiers (GitHub issue #1), acknowledgements
- §3 task 1: experiments already done can serve as verifiers if their outcomes are withheld from publication; agents
  are tested against them in parallel at no further experimental cost. Cites Science Prediction Universe
  (arXiv:2611.15049, 36 authors, verified on the arXiv API): agents agreed far more with one another than with the
  measurements (0.52 vs 0.33 in the abstract; that analysis is on the public tasks, so the text says "hidden
  experimental outcomes", not "unpublished"). Suggested in issue #1.
- Not used from issue #1: IFP "Benchmarking for Breakthroughs" (dated 2025-08-11, not 2025-10); ARIA "Scaling Trust"
  (about trust infrastructure for agents via cryptography and secure hardware, not physics verification);
  Playground Platform / DeltaScience (optional for "open benchmarks"; not added).
- Acknowledgements: thank Shigang Ou and Di Luo for discussions (per user). Typo "reseach" fixed in the ending.
