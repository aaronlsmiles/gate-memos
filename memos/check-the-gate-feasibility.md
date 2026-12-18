---
project: Check the Gate
memo: feasibility
gate: Gate 0
filed: 2026-11-14
written: 2026-12-17
---

# Check the Gate: feasibility memo

**Question.** Does a craft check for finished AI-made films earn its place, and would it be of value? The gate also ruled on the brief's second half, a public ratings and listings site for AI films.

**Why now.** A drawn or filmed film is checked many times before release; a generated one can reach the public with none of those checks. A published automated evaluator of generated films, FilmEval (arXiv 2607.19038), agreed with people per film at r = 0.33 on cinematic presentation (0.55 on consistency, 0.71 on fidelity to the source novel).

**Sandbox.** In scope: a three-layer checker (faults ffmpeg finds, such as freezes and flicker; shot, transcript and sync measurements; a model-answered questionnaire, over three runs); two cold baselines, Gemini and Claude, on the same pinned models and settings; three tests; a pilot with 8 to 12 makers. Out of scope: the ratings site; the full checker; marks for originality and story.

**Validation window.** About 9.5 studio days, plus one to two weeks for the maker pilot. £80 estimated (an AI reviewer said £90 to £100). Stop at £120, "whatever is unfinished".

**Benchmarks** (threshold set on 14 Nov 2026):

| Benchmark | Threshold |
|---|---|
| Latency | n/a, because no time bar was set; time was to be logged per film. |
| Cost per usable result | E5: a five-minute film reviewed for under £5. |
| Feasibility | E1: beats the better baseline on planted defects by 20 points overall and 10 on judged faults, with no more false flags. E2: at least 85% of 40+ notes confirmed true by me and one paid outside checker. E3: at least 80% of judged notes recur over three runs. |
| Friction for the person using it | E4: most of 8 to 12 makers prefer the checker's notes to a baseline's, shown unlabelled; at least half name a new note they would act on. |
| Novelty | n/a, because I ruled originality and story low priority. |

E1's judged-faults bar, E3's judged-only scope and the £120 stop line were added after the AI reviewer's read the same day; the figures above are the approved plan's. The plan said the bars would be "frozen and hashed before any test run".

**Kill rule** (set on 14 Nov 2026): "Fail E1 or E2: stop and write it up (a tool that is no better than a cold prompt, or that sees things that aren't there, has not earned its place; that finding is the card's result)."

**Decision asked for.** Two calls, both mine: build the ratings site or not; start the checker's first stage on these terms or not. An AI reviewer (Fable 5.1, separate from the session that wrote the plan) read it first.

**Sources.** https://studionephele.com/ (Check the Gate listing); arXiv 2607.19038.
