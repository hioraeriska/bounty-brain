# Bounty Brain

**One giant context. No RAG. The whole history, in the model's head at once.**

Bounty Brain feeds the *entire* sanitized history of a make.fun bounty
hunter — winner-pattern postmortems, error lessons, gap lessons, top-rank
rules, and 765 submission records — into SubQ Savant's 4M-token context
window as a single prompt, then asks it for a winner-strategy brief for a
brand-new bounty.

No chunking. No embeddings. No retrieval step deciding in advance which
three paragraphs "look relevant." The model sees the winner patterns, the
mistakes, and the full submission record in the same forward pass, so it
can cross-reference them: *"this bounty tempts you to repeat the generic
one-liner failure from the postmortem, and your own history shows that
failure mode across dozens of entries."* That connection is exactly what
retrieval usually cuts.

## Why 4M context matters here

- **The corpus is the strategy.** Bounty hunting knowledge is not a few
  facts; it is hundreds of outcomes, near-misses, and pattern notes that
  only make sense together. RAG would return fragments. One context keeps
  the whole argument intact.
- **Negative knowledge counts.** Error lessons and losing entries are as
  valuable as winner patterns. A retriever tuned for relevance tends to
  surface winners and bury the mistakes you most need to avoid repeating.
- **It scales with the history.** Today's corpus is ~196k characters
  (~49.5k tokens estimated) and fits in one call with room to spare. As
  the history grows — more submissions, more postmortems, full winner
  texts — the same code keeps working up to Savant's 4M-token window
  without a re-architecture.

## How it works

1. `corpus/` holds the sanitized history (see below).
2. `bounty_brain.py` loads every corpus file, builds one prompt
   (instructions + full corpus + new bounty brief), and makes **one**
   Savant call.
3. Savant returns a strategy brief: read of the bounty, winning angle,
   patterns to use (tied to corpus sections), errors to avoid, a draft
   entry, and pre-submit checks.

## Corpus

| File | Contents | Size |
|---|---|---:|
| `corpus/winners-postmortem.md` | Mined winner patterns per bounty family | 18,852 chars |
| `corpus/error-lessons.md` | Error classes + pre-submit checklist | 26,461 chars |
| `corpus/gap-lessons.md` | Gap classes vs. paid-zone winners | 7,899 chars |
| `corpus/top-rank-rules.md` | Top-rank rules from live-board studies | 30,236 chars |
| `corpus/submission-history.json` | 765 submission records, whitelisted fields only | 112,233 chars |

Total: **195,681 chars (~49.5k tokens estimated)** in one context.

### Sanitization

The corpus is public-safe by construction:

- Submission history keeps **only** `slug`, `title`, `entry_no`, `stage`,
  `score`, and `rank`. Everything else was dropped before export.
- Markdown sources were scrubbed for credentials, addresses, local paths,
  and identifier-shaped strings.
- The committed tree was grep-checked for credential/address patterns
  before publishing: **0 hits**.

Honesty note: the history in this corpus shows **no paid win yet**. Bounty
Brain does not pretend otherwise — the demo brief below says so itself.
The point of the tool is to turn that whole record, wins and losses, into
a better next entry.

## Run it

```bash
# Direct API — set SUBQ_BEARER to your SubQ credential:
SUBQ_BEARER=... python3 bounty_brain.py examples/sample-bounty.md \
    --out examples/sample-output.md

# Or through a local helper that already holds the credential:
python3 bounty_brain.py examples/sample-bounty.md \
    --helper /path/to/subq.py --out examples/sample-output.md
```

## Sample run

Input: [`examples/sample-bounty.md`](examples/sample-bounty.md) — a
one-line bounty, *"The Elevator's Performance Review of the Building,"*
Top 3 paid, blind rounds, final re-judged from scratch.

Output: [`examples/sample-output.md`](examples/sample-output.md) — the
actual brief Savant produced from the full corpus in one call. Highlights:

- It reads the cutoff pressure correctly (rank 3 of ~3,800, final
  re-judged from scratch) and states plainly that the history shows no
  paid win yet.
- Winning angle: the elevator as a named, first-person employee giving a
  deadpan review of a specific building — escaping the generic
  slow/awkward elevator-joke cluster.
- Patterns are cited back to corpus sections (named person/thing, exact
  detail, two beats, one-word reversal punch, 130–200 character band).
- Draft entry it proposed:

> Punctual 340 days straight. Closed the doors on one stroller, which I
> still think about. The penthouse calls me 'the help'; the basement calls
> me 'Mom.' Recommendation: promote me, demote the stairs.

## Category

Built for the SubQ Contextmaxxing Competition, **Best Agent Workflow**
category: an agent workflow that only works because the whole working
memory fits in one context.
