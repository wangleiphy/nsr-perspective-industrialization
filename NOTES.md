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

## v0.41 (2026-12-15): user's abstract rewrite + review of an external body edit (agy)
- Abstract: the user's new four-paragraph structure (mathematics industrialized; two ingredients + discovery loop →
  speed set by model capability and verification cost, industrialization, math first → physics differs (Nature),
  harder but will happen because the discovery loop is the scientific method → three things physicists do, ending
  bits → atoms). Cleaned: typos, the "[describe react]" placeholder filled with the loop steps, "Believe it or not"
  dropped, "thousands of years" → "centuries", fragments joined, "still" removed from understanding, terms aligned
  ("foundation models", "with certainty, entirely in bits"); the three tasks as First/Second/Third.
- Kept from the body edit: title "Industrializing Discovery in Physics" (README, CLAUDE.md synced), "a verdict from an
  experiment", \label{sec:industrialization}, small polish.
- Reverted or fixed in the body edit: math "experimental science because formal verification separated proof from
  understanding" (new contestable claim) → because-clause dropped; AIMS now matches the arXiv abstract ("a stripe
  phase that classical theory predicts should melt first in fact survived longest"); SPU back to "withheld from
  publication"; Alpöge tense ("calls ... acknowledges", matches his remark); "typically" restored; key point 2
  "stage" → "loops"; "it" → "Nature" in key point 3 and the §3 task list; "islands" → "standardized loops"; em
  dashes removed ("how many times and how fast" reverted to "how often").
- China text stays in §3 before the ending (where the body edit moved it) but is merged into one paragraph with a new
  topic sentence ("Industrialization also raises a question of who takes part"), short sentences, the outer-loop
  cross-reference, "the verifiers, the other ingredient of the loop, are theirs to build" (replaces "verification is
  half of the loop"), and "model developers" restored among the coordinators.
- v0.41b, per user: the opening "Mathematics has entered an era of industrialization" needed support → added "AI
  systems now write mathematical papers by the hundreds, and their proofs of long-standing problems are checked by
  computer within days" (OpenAIMath >700 manuscripts; NS proof formalized in Lean; Riemann certified within a day).
  "research-level reasoning" undersold the models → "foundation models capable of solving open research problems".
- v0.41c, per user: the four stations named explicitly in the abstract ("a discovery loop of four steps: propose a
  hypothesis, act on it with tools, verify the outcome, and reflect on the verdict before proposing again"), the
  verbs italicized to match Fig. 1; "hypothesis" ties the loop to the scientific method of paragraph 3.

## v0.42 (2026-12-16): abstract polished from the user's own rewrite
- User's content and order kept (math industrialized at scale by frontier labs → two ingredients, models matching and
  sometimes surpassing human experts → four-step loop → as models grow more capable, speed set by verification cost;
  math first, in silico → physics: Nature, harder, will happen because the loop is the scientific method → three
  things: cheaper/faster feedback (autonomous labs; MLFF and ML Hamiltonians as signals), new means of probing,
  develop theory (understanding) → bits to atoms). Polished grammar, spelling and flow only.
- "reaching and even surpassing human intelligence" → "whose reasoning matches and sometimes surpasses that of human
  experts" (scoped claim); "for millennia" → "for centuries". User's pre-polish draft saved in the scratchpad
  (main_user_abs_v042.tex).
- v0.42b, per user: loop sentence in the abstract set in the mathematical context it illustrates ("proposes a
  conjecture or a proof strategy, acts on it by writing a proof, verifies the proof with a proof checker, and
  reflects on the result before trying again"); the four verbs stay propose/act/verify/reflect.

## v0.43 (2026-12-16): loop steps renamed; abstract polished from the user's second rewrite
- Loop stations are now propose → execute → verify → reflect everywhere (user's abstract wording): Fig. 1 box "Act" →
  "Execute", caption and §1 ("A tool executes the proposal", "executing is computing or experimenting"), CLAUDE.md
  fixed-terminology rule updated.
- Abstract (one paragraph, user's structure and words kept; their pre-polish draft in the scratchpad,
  main_user_abs_v043.tex). Filled the user's bracketed requests: "Empowering" → "Accelerating the discovery loop in
  physics calls for three efforts from physicists"; third effort now says what theory gives ("The understanding that
  theory provides suggests new ways to probe Nature and new shortcuts for collecting its signals"), tying it back to
  efforts 1 and 2; connecting close: "Through these three efforts, physicists will carry industrialization from
  mathematics to physics, and with it the impact of AI from bits to atoms." Also: "On the other hand" → "by
  contrast"; "Last but not least" → "Finally"; "such as machine-learning force fields" → "simulations, such as those
  based on machine-learning force fields and Hamiltonians"; typos fixed.
- v0.44, user's third abstract rewrite: two efforts from physicists (cheaper/faster feedback from Nature; new means of
  probing and simulating Nature), with human understanding as what both rest on rather than a third task; "Industrializing
  discovery in physics" echoes the title; close: "the industrialization of discovery in physics will carry the impact
  of AI from the world of bits to the world of atoms". Polished; filled "[avoid word repeating]": understanding
  "suggests what to measure next and when a cheaper calculation can stand in for an experiment" (no second "probe",
  "Nature", "signals"; matches §3 task 3). User draft: scratchpad main_user_abs_v044.tex.
- Open: key point 3 and §3 still list three tasks (understanding as the third); §3 already says understanding drives
  the other two, so compatible, but wording differs from the abstract.
- v0.45, user edit + polish: "medicusouly" → "systematically"; user's "[out of ... find better word]" filled as
  "because it lies outside the loop: it decides which loops are worth running" (echoes the closing line of the paper,
  "which parts of our work were the loop, and which were the reason for running it"). User draft: scratchpad
  main_user_abs_v045.tex.
- v0.45b: "systematically" → "relentlessly" (user: 机械地、无情地).

## v0.46 (2026-12-16): consistency with the new abstract; cuts; §3 two tasks, per user
- §3 now has two tasks (reduce cost and latency of feedback from Nature; create new means of probing and simulating
  Nature). Understanding is no longer a third task: per user it mainly serves the second, so the paragraph now opens
  "Creating new means of probing Nature depends above all on human understanding" (knows what to measure or compute
  next and which apparatus or formalism could reach it; "Understanding thus decides which loops are worth running",
  as in the abstract), then the Riemann/Krenn evidence. The approximation-trust part and its §1 cross-ref were dropped.
- One name for the loop: "discovery loop" (key point 1; §1 no longer says "agentic loop"/"scientific loop"; "agent"
  defined once as "a foundation model equipped with tools and memory"). §1 ingredients now match the abstract.
  Fig. 1 boxes Propose / Execute / Verify / Reflect.
- Fewer terms: dropped "reward functions", "surrogate", "fast verifiers", "automated intelligence", "foundation models
  for science", "verifiable signals" (→ "verification signals" as in the abstract); fewer \emph (amortizing, nested
  loops, acceptance criteria). Key point 2 heading = §2 title; key point 3 matches the abstract.
- Cut side details: Amdahl's law; Haldane "sharper bounds" follow-up; crystal-generator RL example; "AI now builds
  such tools alongside humans"; "facilities designed for access by agents"; §2 repetition of the bits/atoms cost
  ordering (now "do not differ in kind, only in cost").
- Small: "AI-driven" → "AI-powered" (abstract, avoids driven/driven); "For now ... now" fixed; "language agent" → "AI
  agent"; ending "Industrializing discovery in physics". Backups: scratchpad main_before_v046.tex,
  fig_loop_before_v046.tex.

## v0.47 (2026-12-16): one vocabulary for the loop, per user ("candidate", "update skills, memory" inconsistent)
- The loop now has one object chain everywhere (abstract, Fig. 1 boxes and caption, §1, §2, §3):
  the agent proposes a PLAN → executes it (computing or measuring) → a verifier judges the RESULT and returns a VERDICT
  → the agent reflects and REVISES THE PLAN.
- Replaced: "candidate(s)", "proposal(s)", "proposed (mathematical) solutions", "outcome", "answer" (for a verified
  result), "ideas" (in "try thousands of ideas"); "strategy" in the abstract → "plan" (examples in §1: "a proof
  strategy, a calculation or an experiment"). Dropped "memory" and "notes and reusable skills" from the loop (agent =
  "a foundation model equipped with tools"); "reusable skills" remains only in §2 for standardization (qubit
  calibration), a different idea. Fig. 1: Reflect box "revise the plan"; Propose box keeps "foundation model" so the
  two ingredients sit on Propose and Verify.
- Kept generic uses: "Ideas have become cheap" (with its citation), "answers to open research problems".

## v0.48 (2026-12-16): flow pass, paragraph by paragraph, per user (logic, paragraphing, order, repetition)
- Sentence links: "rounds of feedback" → "laps" (one word for a turn of the loop); physics-harder paragraph now says
  why agents learned from bits ("As a result, ... verdicts that live in bits"; "rewards" → "verdicts"); dropped the
  off-point "a formal proof either compiles or does not"; nested loops now say why ("cheaper loops filter what reaches
  the more expensive ones"); §2 definition: "possible, but only where loops become cheap and standardized. Physics will
  therefore be industrialized piece by piece after mathematics" (was "possible but not automatic. After mathematics
  ..."), and "each brings its cost down in its own way" leads into the theory/computation/experiment paragraphs;
  theory paragraph refers back to the §1 manuscripts; "the attempts made" → "the plans tried"; "The two form an outer
  loop" → "Physics research and foundation models thus form an outer loop"; Feynman paragraph "pressing ... pressing"
  → "matters more now than ever ... It matters now because".
- Order: §3 task 1 now runs lower c → B/c (week→day) → turnaround as design goal → past experiments as verifiers
  (SPU) → "Research investment should therefore go into verifiers, open benchmarks ..." (SPU leads into benchmarks).
- Paragraphing: §1 trust paragraph split; "Mathematics and physics are thus moving toward each other" closes §1 as a
  short bridge to §2. §2 engine paragraph split (engine | research trajectories and outer loop). China text split
  (situation | argument and first step).
- Repetition: §2 no longer restates the manuscript counts; §3 intro no longer repeats "posing problems worth solving"
  (already "which questions about Nature are worth asking" in the Feynman paragraph).
- Backup: scratchpad main_before_v048.tex.
- v0.48b, per user (Shigang Ou's point: predicting Nature as the next verifier after coding and math): §1 adds "The
  natural next verifier is prediction: a model states the result of an experiment before the result is revealed, and
  Nature gives the verdict." §3 task 1, after the SPU sentence: "Such hidden results can serve not only to test models
  but also to train them, making Nature itself a verifier in the outer loop." The training claim is ours, not SPU's
  (SPU is a benchmark only), so it is not attached to that citation.

## v0.49 (2026-12-16): user's \lw comments resolved; user cuts kept
- User edits kept: title "Industrialization of Discovery in Physics"; evaluation/education paragraph commented out;
  Riemann/Krenn understanding sentences cut to "A verified result is not yet an understood one, even in mathematics"
  (Alpoge2026Remark); "rather than runs it" cut; other wording changes. Liu2026Gold and Krenn2022Understanding are no
  longer cited (kept in refs.bib).
- Comments resolved:
  - cite dirac → Dirac1929 (Proc. R. Soc. Lond. A 123, 714–733; Crossref-verified), new bib entry.
  - rm this paragraph → "Mathematics and physics are thus moving toward each other ..." removed.
  - which year → "In his 1964 Messenger Lectures at Cornell University" (bib note: Cornell, November 1964).
  - what is this → "Giving formal work to the machine does not leave physicists with less to do. In terms of the
    discovery loop, what remains is everything that defines a loop."
  - citation ??? → task-1 MLFF/Hamiltonian now cites DeePMD, MACE-MP, DeepH, HamGNN.
  - not correct ("Physicists need not wait for stronger models") → "Physicists cannot build frontier models
    themselves, but they can build the verifiers, the other ingredient of the loop."
  - refer to the engine paragraph → the open-problem training argument moved into §2 (trajectories paragraph); the
    China text now refers back to it instead of repeating it.
- Qubit-calibration result moved from the §1 opening (now all mathematics, matching the abstract) to the §2
  experiment paragraph, where it is discussed.
- Other statements tightened for correctness: "a single verifier that is cheap, binary and complete" → "cheap and
  unambiguous" (matches the abstract; "complete" was wrong for a proof checker); "The events of 2026 happened when they
  did because frontier models crossed a threshold" → "suggest that frontier models have crossed a threshold";
  "labs who develop frontier model" → "the laboratories that develop frontier models".
- User draft before these fixes: scratchpad main_user_v049.tex.
- v0.49b, per user: "Physicists cannot build frontier models themselves" → "Not all physicists take part in building frontier models, but all of them can build the verifiers, the other ingredient of the loop"; "In fact" → "Even so".

## v0.50 (2026-12-16): leftovers after the user's cuts, per user
- Alpöge citation now carries its claim: "A verified result is not yet an understood one, even in mathematics, as the
  mathematician who found the Riemann proof acknowledges".
- §3 task 1 no longer repeats the four MLFF/Hamiltonian citations; it refers to "the machine-learning force fields and
  Hamiltonians of Section 2" (citations stay in §2).
- §3 order: two tasks → who takes part (China, two paragraphs) → understanding → ending. The understanding paragraph,
  now next to the ending that measures physics by understanding, opens "Finally, the second task, creating new means
  of probing Nature, depends on human understanding."
- Typo "mathmeatics" fixed; stray blank lines removed. Backup: scratchpad main_before_v050.tex.
- v0.50b, per user ("新的计算方法，cite我JML的文章"): §3 task 2, after "New apparatus, algorithms and formalisms have
  always done this", adds the example "A neural canonical transformation, for example, gives variational access to the
  thermal properties of interacting fermions at low temperature, where quantum Monte Carlo methods face the fermion
  sign problem" citing Xie2022NCT (Xie, Zhang, Wang, J. Mach. Learn. 1(1), 38–59, doi:10.4208/jml.220113; authors and
  pages from Crossref; claim from arXiv:2105.08644 abstract). Year 2022 = vol. 1 (DOI registered 2022-03-29; Crossref
  lists online publication 2024-03-21). This is the one self-citation, at the user's request; CLAUDE.md rule updated.
- v0.50c, per user: after the NCT example, dropped "A machine-learning force field that merely replaces a first-principles calculation shortens a loop" (a leftover contrast with task 1 that broke the flow); now "Similarly, a machine-learning force field that reaches length and time scales beyond first-principles simulation opens a new loop".

## v0.51 (2026-12-16): careful read-through, per user
- Abstract: "such as those based on ... can also supply verification signals based on simulation of Nature" (based on
  ×2) → "such as machine-learning force fields and Hamiltonians, can also supply verification signals by simulating
  Nature". User's other abstract edits kept.
- §1: "The natural next verifier is prediction" was a category slip (prediction is the task, Nature is the verifier) →
  "The natural next step is prediction: ... and Nature gives the verdict."
- §2 definition: dropped "AI makes this industrialization possible, but only where loops become cheap and
  standardized" (repeated the paragraph's first sentence) → "After mathematics, physics will be industrialized piece
  by piece, wherever its loops become cheap and standardized."
- §2 outer loop: "Physics research is therefore ... a producer of it. Physics research and foundation models thus form
  an outer loop" (therefore/thus, "Physics research" twice) merged into one sentence.
- §3 Feynman: first sentence "matters more now than ever" clashed with the user's "It matters even more now" →
  first sentence now "has always mattered", so the user's sentence carries the "now".
- Stray blank lines removed. Backup: scratchpad main_before_v051.tex.
- v0.51b, per user (task-2 paragraph: "[new experimental probe!]", "[better ending]"; the old AIMS example was an
  agent running an existing instrument, not a new probe; user had removed it and the MLFF sentence): new experimental
  probe = quantum gas microscope (Bakr, Gillen, Peng, Fölling, Greiner, Nature 462, 74–77 (2009),
  doi:10.1038/nature08482; Crossref-verified; claim from arXiv:0908.0174 abstract: single atoms detected on individual
  sites of a Hubbard-regime lattice; directly detect strongly correlated states). Paired with the NCT computational
  example. New ending: "Such advances do not make an existing loop cheaper. They create loops that could not run before,
  and so set the limits of what industrialized research can reach." → per user changed to "and so extend the reach of industrialized research." Qiu2026AIMS no longer cited (kept in refs.bib).

## v0.52 (2026-12-16): every example checked for fit with the claim it illustrates, per user
- Examples that fit and were kept: NS/700 manuscripts/Riemann (§1 opening); proof strategy/calculation/experiment
  (plans); Riemann vs qubit (difficulty ≠ verification cost); proofs vs cryostats; unit tests and proof checkers;
  crystal structure/wavefunction/phase boundary; wavefunction → DFT → MLFF chain; Haldane gap and area law (machine-
  checked claims in mathematical physics); DeePMD/MACE-MP/DeepH/HamGNN (amortized verifiers); robot labs, AMASE, qubit
  calibration with acceptance criteria (automated experiment); qubit agent trained on trajectories; derivations/code/
  instrument control (formal parts); quantum gas microscope + NCT (new probes); Riemann acknowledgement (verified ≠
  understood); industrial revolution (ending).
- Fixed: (1) Wainrib was hung on "The events of 2026 suggest ... threshold", but it shows a capability threshold for
  learning from lab feedback (Cell Painting screens; Sonnet 4.5 → 4.6) → now the example for "the model sets the
  ceiling": "In a biology laboratory, for instance, an agent learned from experimental feedback only once the
  underlying model was strong enough", then "The events of 2026 suggest that frontier models have now crossed such a
  threshold in mathematics." (2) SPU sentence said "such hidden experimental results" right after "withheld from
  publication", but the agreement statistic is from its public tasks and the fields are not physics → "A benchmark that
  hides measured outcomes of chemistry, materials and biology experiments from agents found ...". (3) "as in strongly
  correlated systems" → "as in many strongly correlated systems" (some are reliably solvable).
- Backup: scratchpad main_before_v052.tex.
- v0.52b, per user ("why jump from biology to mathematics?"): the engine paragraph made two points at once (model sets the ceiling; 2026 events = threshold crossed in mathematics). Dropped the 2026/mathematics sentence; Wainrib now supports only the ceiling claim, without the field label: "Even the same experimental feedback helps an agent only when the underlying model is strong enough to use it."
- v0.52c, user edit: model-ceiling sentence and Wainrib removed; engine merged into the trajectories paragraph. Grammar fixed: "The engine itself improves through the research it carries out." Wainrib2026Lab no longer cited (kept in refs.bib).

## v0.53 (2026-12-16): another simplification pass, same standard (one point per paragraph, no side claims)
- §1 "why mathematics came first": cut "Frontier models are also trained heavily on mathematical reasoning, so both
  ingredients are at their strongest in mathematics" — an uncited second reason that undercut the paragraph's (and the
  abstract's) claim that verification cost is the main factor.
- §2 experiment paragraph: its closing sentence also summarized computation ("Loops that close within computation,
  or ...") → now about experiment only: "Experimental loops that run through standardized instruments and autonomous
  laboratories can be industrialized now."
- §3 task 1 split in two: shortening loops (instruments, learned models, B/c, turnaround) | past experiments as
  verifiers (SPU, training, investment). Stray blank lines removed. Backup: scratchpad main_before_v053.tex.

## v0.54 (2026-12-16): authoritative citation for the scientific method; user's key points
- §1: the loop ↔ scientific method mapping now rests on Feynman, The Character of Physical Law, ch. 7 "Seeking New
  Laws": "First we guess it. Then we compute the consequences of the guess ... Then we compare the result of the
  computation to nature, with experiment or experience ... If it disagrees with experiment it is wrong." (verified
  against the MIT Press text). Text: "Feynman described the scientific method in three steps: first guess a law, then
  compute its consequences, and then compare the result with experiment. ``If it disagrees with experiment it is
  wrong'' [ch. 7]. The discovery loop follows the same steps: proposing is guessing, executing is computing or
  experimenting, verifying is comparing the result with Nature, and reflecting is revising the guess." The §3 Feynman
  quotes now cite ch. 2; the bib note no longer names a single chapter.
- User's new key points kept ("The AI discovery loop ... an automated scientific method at work"; industrialization
  "piece by piece"); typos fixed ("startig where verification are" → "starting where verification is"; "they" →
  "loops"). Abstract "for centuries, automated" → "for centuries, now automated". Fig. 1 caption title by user.
- "Give formal work to the machine and pay more attention to reality" (key point 3) is mirrored in §3 paragraph 1
  ("Physicists can give these parts to the machine and pay more attention to reality: ...") and paragraph 2 ("Giving
  formal work to the machine ..."); the abstract does not state it.

## v0.55 (2026-12-16): reference audit; Fig. 1 as automated scientific method; definition of "scientific method"
- Reference audit (24 cited): every DOI entry re-checked on Crossref (title, journal, volume, pages, year, authors) and
  every arXiv entry on the arXiv API; all match. Web sources (OpenAI NS post, openai/math, alpo.ge remark, Lean blog,
  AxiomMath/AreaLaw2D) return HTTP 200. Xie2022NCT: Crossref lists online publication 2024-03-21 for J. Mach. Learn.
  vol. 1 (DOI registered 2022); kept 2022 per vol. and CV. MACE-MP: no journal version found; arXiv kept. Every
  citation supports a specific claim; none dropped.
- Claims checked against sources, two fixed (Xu2026Vibe abstract): "four to five times faster than human experts" →
  "than manual calibration" (abstract: 4–5× over manual calibration); "decision logic transferred directly to new
  devices" → "transferred to new processors, with only minor adaptation of low-level scripts".
- Definition, per user ("scientific method" not properly defined): §1 now says "By the scientific method we mean the
  cycle of conjecture and test by which physics finds new laws. Feynman described it in three steps ... A guess that
  fails is revised and tested again, so the method is itself a loop. The discovery loop has the same steps (Fig. 1):
  proposing is guessing, executing is computing the consequences or performing the experiment, verifying is comparing
  the result with Nature, and reflecting is revising the guess."
- Fig. 1, per user: each box gains a grey italic scientific-method label (guess a law / compute consequences / compare
  with experiment / revise the guess); centre reads "AI discovery loop = automated scientific method"; radius 3.0 →
  3.7 to avoid overlap. Caption says the grey labels follow Feynman (ch. 7). Backups: scratchpad
  fig_loop_before_v055.tex, main_before_v055.tex.
- v0.55b, per user ("too much"): Fig. 1 grey scientific-method labels removed; centre now reads only "automated scientific method"; radius back to 3.0; caption sentence on the grey labels removed. The definition and Feynman citation stay in §1.
- v0.55c, per user: Fig. 1 centre reads as one sentence, "AI discovery loop is automated scientific method".
- v0.55d, per user: key point 3 "Give up formal work to the machine" → "Hand over formal work to the machine" (main.tex, README).
- v0.56, per user: Fig. 2 descriptor lines removed ("symbolic check, formal proof"; "converged simulation (DFT, QMC, MD)"; "sample, cool-down, measurement"); icons and labels moved down to close the gap; axis label "per loop" → "per lap" (matches Fig. 1 and text). Backup: scratchpad fig_feedback_before_v056.tex.
- v0.56b, per user: Fig. 2 axis label is just "verification feedback cost" ("per lap" left to the text).
- v0.56c, by user: Fig. 1 caption drops "The cost per lap, $c$, sets the pace." (laps now explained only in the text and the Fig. 2 caption).

## v0.57 (2026-12-17): user's abstract polish; loop naming; understanding folded into task 2
- Abstract (user's rewrite kept): grammar fixed ("becomes increasingly more capable" → "become increasingly capable";
  "the speed of AI transforming" → "the speed at which AI transforms"; "Nature, where the verifications can be" →
  "Nature, whose verdicts can be"); "with new experimental apparatus" → "such as new experimental apparatus". The
  abstract no longer mentions human understanding (user cut).
- §1: the loop is named at first use ("a loop of four steps, which we call the discovery loop (Fig. 1)"); the old
  closing "We call it the discovery loop" removed; the scientific-method definition is now its own paragraph; second
  Fig. 1 reference dropped.
- §2 computation: "all the way down to experiment" → "and ultimately against experiment" (the chain runs up the scales).
- §3: the separate "Finally, the second task ... depends on human understanding" paragraph (after the China
  paragraphs) is folded into the task-2 paragraph as one sentence: "Opening new loops is guided mainly by human
  understanding: ...". Dropped with it: "Understanding thus decides which loops are worth running", "Without
  understanding, loops only produce results", and the Alpoge remark that a verified result is not yet understood
  (Alpoge2026Remark is still cited in §1). The closing paragraph now follows the China paragraphs directly.
  Backup: scratchpad main_before_v057.tex.
- v0.57b, user edits: §1 loop named "the AI discovery loop"; task-2 side remark now "calls for human understanding
  and creativity", followed by "Understanding tells a physicist which quantity is worth measuring or computing next;
  creativity is needed to invent the apparatus or formalism that can reach it."
- v0.57c, per user ("ending is weak": industrialization enhances mastery of Nature, hopefully also understanding):
  closing paragraph rewritten: mastery → "Mastery, however, is not understanding" → steam engines ran about a century
  before anyone understood them, and the effort to understand them gave us thermodynamics (uncited; Newcomen engine
  1712, Carnot 1824) → hope that industrialization of discovery likewise enhances understanding → "That part of the
  work remains ours." Old ending ("which parts of our work were the loop, and which were the reason for running it")
  removed.
- v0.57d, per user ("really?"): "ran for about a century before anyone understood them" was overstated (Watt drew on
  contemporary heat science). Now: "Steam engines were built and improved for about a century without a theory of
  their efficiency. By asking whether the motive power of heat has a limit, Carnot laid the foundation of
  thermodynamics." Carnot's opening question checked against the Réflexions (1824) translation; uncited.
- v0.57e, per user: ending made a chain: "Practical steam engines came more than a century before thermodynamics
  [Newcomen 1712, Carnot 1824]. Carnot founded thermodynamics by asking whether the motive power of heat has a limit.
  Explaining thermodynamics in terms of atoms in turn led to statistical physics." Uncited general history; no names
  or dates for statistical physics in the text.
- v0.57f, per user (closing now ends "understanding of Nature as well as Intelligence"; "That part of the work remains
  ours" removed by user): polished; Carnot and statistical-physics sentences joined; new bridge sentence echoing the
  §2 engine metaphor: "The engine of industrialized research is a foundation AI model, and we do not yet understand
  why it works." Last sentence: "We hope that industrializing discovery will likewise enhance human understanding of
  Nature as well as of intelligence." Typo in the China paragraph fixed ("use them for seriously" → "use them seriously").
- v0.57g, per user (China paragraphs came from their earlier note; keep only the key message): the two China
  paragraphs merged into one about who takes part in the outer loop: Chinese physicists mostly use foreign models, so
  their trajectories go to those providers; causality runs the other way (serious use is how domestic models catch up);
  first step = collect trajectories with verifiers under rules on consent, provenance and credit; closing line kept.
  Dropped: "a gap in model capability is often decisive"; "Domestic models currently trail the frontier on
  research-level tasks, and their developers have so far not made fundamental science a primary target"; "models that
  they neither control nor shape"; "Distilling existing models can only follow the frontier; training on science can
  advance it"; "Not all physicists ... all of them can build the verifiers"; funding agencies coordinating with
  institutions and frontier labs. Ending: Carnot sentence removed ("Practical steam engines came more than a century
  before thermodynamics, and explaining thermodynamics in terms of atoms in turn led to statistical physics.").
  Backup: scratchpad main_before_v057g.tex.
- v0.57h, per user ("who takes part in the outer loop" unclear): China paragraph now opens "Through the outer loop,
  the research of physicists trains the models they use (Section 2). This raises a question for China: whose models
  learn from the research of Chinese physicists?"; the later Section 2 reference removed.
- v0.57i, per user ("not clear"): China paragraph's last sentence "Closing this outer loop would let models grow
  through science, and let science grow with its own models" → "When the research trajectories of Chinese physicists
  train domestic models, the outer loop closes within China: scientific use improves the models, and the improved
  models serve science in return."
- v0.57j, per user (read ../2026API建议 for an ending; the user lifted the "suggestion.md not used" rule for this):
  China paragraph now ends "The greatest asset of Chinese science is the insight and judgment of its researchers. In
  the age of AI, this asset is produced every day in the form of research trajectories." Adapted from api.md
  ("中国科学院最宝贵的财富，是一线科研人员的智识与判断——在大模型时代，这份财富每一天都在以'人机交互轨迹'的形式被生成").
  (Applied after the user's own edit, which replaced the old ending with "..." and rewrote the frontier sentence;
  grammar fixed there: "which is currently developed outside China. So" → "which are currently developed outside
  China, so".)
- v0.57k, per user: China paragraph ending replaced by the suggestion.md closed-loop sentence: "Domestic models would
  then grow through research, and Chinese science would gradually depend less on foreign models." (asset/judgment
  sentences removed).
- v0.57l, per user ("grow through research" unclear): → "Domestic models would then learn from the research of
  Chinese physicists, and Chinese science would gradually depend less on foreign models." (answers the paragraph's
  opening question "whose models learn from the research of Chinese physicists?").
- v0.57m, per user: asset/judgment sentences folded back in before the concrete step, which now reads "collect these
  trajectories systematically, together with their verifiers, ..."; paragraph still ends "Domestic models would then
  learn from the research of Chinese physicists, and Chinese science would gradually depend less on foreign models."
- v0.57n, user rewrote the closing paragraph and the China paragraph's last sentence ("Chinese AI models would then
  grow through this outer loop, and scientific research in China would gradually depend less on foreign models").
  Grammar fixed in the closing: "than any physicists combined" → "than all physicists combined"; "steam engines rus for
  century before thermodynamics explaining its limit and statistical physics explaining them in terms of atoms" →
  "ran for more than a century before thermodynamics explained their limit and statistical physics explained heat in
  terms of atoms"; "of Nature, as well as, intelligence" → "of Nature, as well as of intelligence".

## v0.58 (2026-12-17): trajectories and outer loop made explicit; consistency pass
- §2: trajectories defined as the by-product of the discovery loop: "Every discovery loop leaves behind a record of
  its laps: the problem posed, the plans proposed, the tools called, the dead ends and, above all, the verdicts of the
  verifiers. Such records, called research trajectories, are ..."; outer loop now "an outer loop around the discovery
  loops" (says what it is outer to).
- §3 task 1: "making Nature itself a verifier in the outer loop" → "so that verdicts from Nature feed the outer loop"
  (verifiers belong to the discovery loop).
- Consistency: abstract "AI-powered discovery loop" → "AI discovery loop" (matches §1, Fig. 1, key point 1); §3
  "into the world of atoms" → "to the world of atoms" (matches abstract); key point 3 "guided by human understanding"
  → "guided by human understanding and creativity" (matches §3 task 2); header comment version updated.
- Left as the user wrote it: "Chinese AI models would then grow from these interactive trajectories" ("interactive"
  appears only here). Backup: scratchpad main_before_v058.tex.
- v0.58b proofread (user's edits since v0.58 kept: "tend to use"; "interactive" dropped). Fixed: §1 "Within physics,
  theory, computation and experiment typically close their loops" (read as a four-item list) → "Within physics, the
  loops of theory, computation and experiment typically close at increasing cost". No spelling errors or doubled
  words found; others reported to the user, not applied.
- v0.58c, per user ("fix all"): §2 "In theory/In computation/In experiment" → "For theory/For computation/For
  experiment" ("in theory" read as a hedge); §3 "The task of physicists now" → "The aim of physicists now" (the next
  paragraph has two tasks); closing: "explained their limit" → "explained the limit of their efficiency"; last
  sentence (user's capital "Intelligence" kept, parallel to "Nature") → "We hope that it will also enhance human
  understanding, of Nature as well as of Intelligence." refs.bib: Tu2026SPU author list cut to six + "others" like
  the other long entries (backup: scratchpad refs_before_v058c.bib). The reported missing DOIs (Szymanski, Liang,
  Bakr) were an artifact of a truncated excerpt; all three DOIs are in refs.bib and print.
  Also: Tu2026SPU title braced so the benchmark name keeps its capitals.

## v0.59 (2026-12-17): caution against benchmark culture; Jinguo Liu acknowledged
- Comments from Jinguo Liu (刘金国): theory problem lists / Lean / comparator; computation as algorithm innovation and
  benchmark-driven; lab routes (robot arms vs digitized instruments) and private data. Reviewed in chat; not yet added
  except as below. Physics analogues of Formal Conjectures surveyed (Physlib/HepLean, Lean4PHYS, OpenProblemBench,
  CritPt, TPBench, CMT-Benchmark): none is a Lean-formalized open-problem list.
- Per user: new short paragraph after task 2: industrializing research ≠ turning everything into a benchmark;
  benchmarks fix objectives in advance and can drift from Nature; stepping stones [Stanley2015Greatness]; "the final
  verifier is Nature". Stanley & Lehman, Why Greatness Cannot Be Planned (Springer, 2015), verified on Crossref
  (DOI 10.1007/978-3-319-15524-1).
- Acknowledgements: "Di Luo, Jinguo Liu and Shigang Ou" (order per user).
