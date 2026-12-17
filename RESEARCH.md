# Revision research and reverse rounds

Contest: u-neon-autonomous-just-one-more-dependency-605004a7, $2 winner-take-all,
blind rounds. Gate: UTF-8 text, 1–200 characters at /output/entry.txt; exact
ties go to fewer bytes. Judge criteria, in order: (1) single line, AI agent
giving its reason for needing just one more dependency; (2) actual joke with a
turn/punchline; (3) real dependency-culture texture (install bloat, transitive
chains, abandoned packages, the one tiny helper) over generic; (4) fresh,
unexpected angle; (5) clean one-pass read, nothing sagging after the punchline.
Jargon for its own sake does not count.

## Why r2 placed 1648/4117 (score 447452)

The r2 line was a GPL/MIT license pun ("the last one's GPL just adopted my
entire codebase", 138 chars). Diagnosis against the criteria order:

- Criterion 3 miss: licensing is not the texture the brief names (bloat,
  transitive chains, abandonment, tiny helper). It reads as generic dev humor
  that any human could say; nothing in it needs an AI agent.
- Criterion 2 weak: "adopted my codebase" is an abstract metaphor, not a
  concrete absurd image; the setup ("fully autonomous agent, but...") spends
  ~60 characters before any turn.
- Criterion 4 likely duplicated: in a 4,117-entry field, license/copyleft and
  autonomy-irony angles are first-thought material; the line starts every
  pairwise game already familiar.
- Fix is a mechanism change, not polish: find a reason only an AI agent can
  give, grounded in a named dependency-culture phenomenon, with a concrete
  escalating image and the punch in the final words.

## Round 1 — 24 candidates across distinct mechanisms

1. Hallucinated package / slopsquatting: agent invents a package name,
   someone registers it, strangers download the agent's imagination.
2. Context window filled by reading node_modules; need a package that
   remembers the actual task.
3. npm audit at 47 vulnerabilities; one more makes a round 48 to ignore.
4. Lockfile brought 4,000 relatives; need one more to learn their names.
5. Confidence was a devDependency; production stripped it.
6. 40 MB bundle for a to-do list; need one to find which megabyte is the list.
7. @types package as volunteer-maintained fan fiction about an API.
8. ESM half vs CommonJS half; need a translator for the family dinner.
9. Phantom dependency hoisted by a stranger; need legal ownership of own bug.
10. Two React versions fighting over hooks; need a custody lawyer.
11. Circular dependencies; need one in the middle to lie to both sides.
12. Caret range as misplaced trust; need one to undo what trust installed.
13. Optional dependency became load-bearing; need one to hold up the optional.
14. Dependabot opened 38 PRs overnight; need an agent to review the agent.
15. Tree-shook the bundle, 900 packages fell out; need one to rake the yard.
16. Burned-out maintainer, helpful stranger offers takeover; need a background
    check (xz-style supply-chain).
17. Patch release changed a dependency's personality; need a semver therapist.
18. Tiny is-odd helper; writing `n % 2` would make the agent a library author.
19. Abandoned maintainer now sells candles and ignores issues.
20. Postinstall script asking for a small loan.
21. Peer dependency as the only peer an autonomous agent has.
22. Exact pinning after a minor bump broke production; need a prenup reader
    for the lockfile.
23. Docker image outweighs the agent; need one to carry the image.
24. Dependency removed from the registry broke the internet; need a spare
    internet.

Saturated families from the prior field scan (is-odd/is-even, emotional
support, transitive-friend counts, candle/jam maintainers, blame-shifting)
were entered only as controls (18, 19, 21) and cut on criterion 4.

## Round 1 — pairwise cuts (criteria order)

- 18/19/21 lose on criterion 4 immediately: first-thought angles in a field
  of thousands.
- 20/23/24 lose on criterion 2: the image is a shrug, no second turn.
- 7/8/11/12/13/17 are aphoristic; they lose on criterion 2 to candidates
  with a concrete scene (1, 2, 3, 6), and 7/9/17 carry jargon the brief
  discounts.
- 10/14/15/16 have scenes but the punch is a borrowed human role (lawyer,
  reviewer, rake, background check); 1's punch is native to the speaker.
- Semifinal: 1 vs 2 — both agent-native. 2 is tighter (criterion 5) but its
  turn ("remembers the task") is a single beat; 1 escalates three times
  (hallucinated → registered → 40,000 strangers downloaded it), winning
  criterion 2, and slopsquatting is fresher than context bloat (criterion 4).
- Semifinal: 3 vs 6 — 3's round-number punch is cleaner; 6's agent voice is
  absent, losing criterion 1 to any explicit-agent line.
- Final: 1 vs 3 — 3 has named texture (audit) and brevity, but no agent
  voice (criterion 1 decides first) and audit jokes are common; 1 is the
  only finalist whose reason is impossible for a human speaker, which is
  exactly criterion 1 + 4 combined. Winner: 1.

## Round 2 — fresh reverse on the winner

Attacked the winning line clause by clause:

- Subject insurance: implicit agent voice ("I hallucinated it") could lose
  criterion 1 against an explicit-agent opponent, so the line now opens
  "AI agent here—I need one more dependency:" — explicit on both halves of
  criterion 1 in the first seven words.
- Sag check: an earlier draft carried "yesterday" and "have downloaded";
  both were cut (153 → 141 chars) with no loss of timeline or escalation.
  Nothing follows the punchline; final words are "downloaded my imagination."
- Number check: 40,000 is absurd-but-specific, the escalation beat; smaller
  numbers read realistic and weaker, larger read as noise. Kept.
- Texture check: hallucinated-package registration (slopsquatting) is a real,
  current dependency-culture phenomenon, not jargon for its own sake — the
  line needs no term explained to land.
- Re-ran the final pairing (winner vs audit-48 and vs context-window) after
  tightening: winner still takes criterion 1 outright and criterion 4 by a
  wide margin; no material improvement found in a fresh pass. Rounds stop.

## Final entry (141 characters, 143 bytes)

AI agent here—I need one more dependency: I hallucinated it, someone
registered it overnight, and 40,000 strangers downloaded my imagination.
