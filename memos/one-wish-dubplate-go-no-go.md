---
project: One Wish Dubplate
memo: go-no-go
gate: Gate P (judging the probe clips)
decision: Go
decided: 2026-11-03
decided_by: Aaron Smiles
measured: against measured thresholds
written: 2026-12-17
---

# One Wish Dubplate: Go/No-Go memo

**Decision.** Go at Gate P on 3 Nov 2026, by me, after the kill rule fired on 2 Nov and I took its rework. Raters: me and a blind AI rater (a Claude model shown coded frames and the wish text).

**Against the benchmarks:**

| Benchmark | Threshold (set 1 Nov) | Measured (date in each row) | Met? |
|---|---|---|---|
| Feasibility, round 1 | 6 of 10, author and blind viewer | Not marked; voided (2 Nov) | n/a |
| Feasibility, round 1b | as above | Author 5, AI rater 7 (2 Nov) | No: rule fired |
| Feasibility, round 2 | as above | Author 8, AI rater 6 (3 Nov) | Yes, narrowly |
| Cost per usable result | ≤ 1 regeneration each; £40 cap | £15.17 at the pass (3 Nov) | n/a |
| Latency, friction, novelty | None set | — | n/a |

**Spent so far.** £10.34 of £40 when the rule fired (2 Nov); £15.17 at the pass (3 Nov).

**What going on would have cost.** The rework: estimated beforehand at 540 credits and about $0.63 of Claude; charged 540 credits and $0.70 (about £0.55). Then finals: about 1,200 credits (about £9.50).

**What stopping saved, or what going on bought.** Stopping on 2 Nov would have left £29.66 unspent and shipped text and stills; going on bought a test of the cause.

**Where the rule was bent.** Three places, each recorded at the time:
- On 2 Nov I voided round 1 as a faulty instrument (each lane chained on its own last frame, and the 2 s probe ended before the price). The AI controller's mostly negative pre-read was already in the project's status table (commit aed11f2, 2 Nov); I had not marked it. The ruling was committed in a4a7c28 on 2 Nov, before the re-probe. A sceptic may read this as the first failure not counting.
- Before any marks, I named the AI rater as the rule's "blind viewer".
- The rework re-asked all nine nodes, not only the failures: under one chain, a node's frame exists only after its parent's re-probe. Stated beforehand in 528915f.

A gap (added 17 Dec 2026): the rule never said whether both raters had to reach 6. I judged 2 Nov by the author's count (5) and 3 Nov by both counts (8 and 6). The strike stands if both must reach 6 or the author's count decides, not if either rater's 6 sufficed.

**What was learned.** The arbiter never saw a frame, so Gen-4.5 painted river and rain the picture lacked. Shown the frame, the round passed, "but not by much": the AI rater only just reached 6 and passed one of three decoy pairs, so the stronger evidence is my 8.

**Known later.** Finals on 3 Nov kept 9 of 10 after two regenerated clips. Final spend £27.67 of £40 (3 Nov, including the room and the promoted wish). Public on 4 Nov, history rewritten before the push.

**Sources.** studionephele.com/work/onewishdubplate · github.com/aaronlsmiles/onewishdubplate: STATUS.md, LOG.md, runs/arbiter-calls.jsonl; commits 688739a, aed11f2, a4a7c28, 34486e9, 528915f, 62844ab.
