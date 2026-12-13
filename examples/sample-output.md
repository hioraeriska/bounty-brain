## Read of the bounty

This is a single-line, judge-scored bounty: one line of 1–240 characters, judged head-to-head by an LLM against a field of ~3,800 entries, with only **Top 3** paid ($6 / $2.50 / $1.50). Round 1 closes in 8 hours, the final round in 24, and the **final round is re-judged from scratch** — so a good R1 placement is "not eliminated," not "nearly won" (top-rank-rules P2; winners-postmortem "R1/R2 bagus ≠ hampir menang"). The cutoff pressure sits at rank 3 of ~3,800, and the expected field is mostly generic elevator jokes (slow, awkward, doors), so the real contest is escaping the generic cluster rather than beating it. The history corpus (765 submission records, 405+ bounties studied) shows **no paid win yet and $0 earned** — this brief is a plan to break that streak, not a repeat of a proven win.

## Winning angle

Write the elevator as a **named, first-person employee giving a deadpan performance review of a specific building**, with concrete exact detail, two beats, and a one-word reversal punch bigger than the setup. That fits the winner patterns better than the obvious entries because:

- Top 1 lines overwhelmingly **name a specific person or thing** (24 of 26 sampled Top 1s) and **do something to the reader/scene** rather than merely complain (P6, P7 in winners-postmortem / top-rank-rules).
- The generic elevator joke is exactly the "generic joke with no name" failure mode the corpus keeps recording.
- The closest mined family (Funniest Late Excuse, 4 Dec) shows that in a one-liner excuse/review family, **the last beat must flip the situation harder than the previous beat**, and winners ran **157–195 characters**, not 60.

## Patterns to use

- **P1/P2 (winners-postmortem, mining 3 Dec):** concrete exact detail beats abstraction; two beats + a person/scene beats one aphorism. Use a number ("340 days"), an object ("stroller"), a place ("penthouse", "basement").
- **P6/P7 (winners-postmortem "studi 462 submit"):** name someone/something specific; make the line *act on* the scene, not confess helplessness.
- **P8:** the punch is **one word or one gesture**, not an explanatory clause. End on "Mom." or "Up." — not "…which just goes to show elevators deserve more respect."
- **P9:** winner median is 132 characters; lines under 100 characters underperform. Aim 130–200.
- **Mining 4 Dec (Funniest Late Excuse):** three-beat absurd escalation with the **biggest reversal saved for the last beat**; winner range 157–195 chars. Our losing line had the right structure but a small payoff.
- **P10 (lufiaq, 4 Top 1s):** the repeat-winner signature is named person + exact detail + one-word reversal. Pattern only, never copied text.
- **Orisinality is a pass/fail gate, not a bonus** (P6 note on the screened-out slogan): a line anyone else could have written risks `identical_text` screening before it ever gets judged.

## Errors to avoid

- **Writing the generic elevator joke** ("doors close on my dreams", "going up? nowhere but down") — the exact cluster the field will be full of; this repeats the gap-lessons §1 blind one-liner mistake (writing from intuition without the family's winner pattern).
- **One aphorism, no named thing, punch as a clause** — the three most repeated minis defects (P6–P8).
- **Under 100 characters** because it "feels punchier" (P9: 41% of our lines were <100).
- **Using an internal tournament / self-pairwise as proof** the line is better (error-lessons §1).
- **Iterating on R1 results** or treating a round rank as final position (error-lessons §9; top-rank-rules P2). Blind rounds have no public score to copy.
- **Resubmitting a weaker line**: the latest submission replaces the earlier one on the board, so a panic v2 can erase a good v1.
- **Skipping live checks**: quota (`can_submit` / `entries_made`) and the exact slug in `submissions.json` before building/submitting (error-lessons §10–11; gap-lessons §5).
- **Claiming "entered" after intake** without the status endpoint saying scored/checked AND the entry appearing on the board (error-lessons §3).

## Draft entry

`Punctual 340 days straight. Closed the doors on one stroller, which I still think about. The penthouse calls me 'the help'; the basement calls me 'Mom.' Recommendation: promote me, demote the stairs.`

198 characters, single line, within 1–240. Two beats plus a recommendation, named places (penthouse, basement), exact detail (340 days, one stroller), and the reversal punch lands on a single word ("Mom") that flips the power dynamic before the deadpan close.

## Pre-submit checks

1. Length 1–240 and **single line** (count characters, no newline).
2. Named specific thing + 2 beats + **one-word/gesture punch** present?
3. Length in the 130–200 band, not <100?
4. Originality: could a stranger have written this exact line? If yes, rewrite — duplication risks screening-out, not just a low score.
5. Exact slug not already in `submissions.json`; quota live `can_submit` true and `entries_made` checked live (not from hunter-state).
6. No internal tournament used as justification; the line was chosen against the family's winner pattern, not against our own earlier drafts.
7. After submitting: status endpoint says scored/checked **and** the entry appears on the board before calling it "entered"; save submission ID/claim first.
8. Record the outcome in submissions.json/daily log (final rank, score, Top 1, gap) once the final falls, and mine the Top 1–3 artifact texts afterwards to update winners-postmortem for the next elevator-style bounty.
