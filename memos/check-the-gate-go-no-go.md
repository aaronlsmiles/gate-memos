---
project: Check the Gate
memo: go-no-go
gate: Gate 0
decision: Go (checker) / Stop (site)
decided: 2026-11-14
decided_by: Aaron Smiles
measured: before any measurement
written: 2026-12-17
---

# Check the Gate: Go/No-Go memo

**Decision.** Go (checker) / Stop (site) at Gate 0 on 14 Nov 2026, by me.

*Stop* (my word that day was "parked"): the public ratings and listings site for AI films, before any build. My words that day, in part: "AI films are already included in other established film databases, so it is a red ocean". IMDb's rules already admit AI films and, with a proper release, so do TMDb and Letterboxd; six small AI-film catalogues existed. The research found TMDb and Letterboxd lacked roughly 40 to 50 % of the notable AI films it checked (IMDb could not be checked), and no catalogue had critics, timecoded evidence or real traffic: a gap, not yet a market.

*Go:* the checker, which had to earn its place first. An AI reviewer read the plan and returned "accept with changes", with no blocks. I answered "Accept all, with the changes".

**Against the benchmarks:** nothing was measured. The bars were written into the plan I approved on 14 Nov, but never frozen or hashed: the freeze was a later step that never ran.

| Benchmark | Threshold (set 14 Nov 2026) | Measured | Met? |
|---|---|---|---|
| Cost per usable result | Under £5 per five-minute film | Not measured | n/a |
| Feasibility (E1–E3) | As in the feasibility memo | Not measured | n/a |
| Friction (E4) | Most makers pick the checker's notes | Not measured | n/a |
| Latency, novelty | No bar set | n/a | n/a |

**Spent so far.** No spend recorded on either half (as of 14 Nov 2026); nothing had been built.

**What going on would have cost.** The checker's first stage: about 9.5 days and £80, stopping at £120. The whole checker: about 19 studio days and about £240 (range £180 to £320). No build cost was recorded for the site.

**What stopping saved, or what going on bought.** Stopping saved the site's build, which was never costed. Going on bought a test that could kill the checker for at most £120.

**Where the rule was bent.** Nowhere: there was no result to bend a rule against. The bars changed once, on 14 Nov, after the AI reviewer's read and before any test, in the approved plan.

**What was learned.** Design lessons only. As first worded, two bars could be passed by the ffmpeg layer alone while the model-judged layer added nothing, so they were split by layer. The baselines were matched to the checker's sampling settings, and a planted identity fault was added.

**Known later.** Paused on 17 Nov 2026; no reason was written down at the time. The plan noted the same day that nothing of the first stage had been built. (added 17 Dec 2026) Paused indefinitely, until it can pivot or be stopped.

**Sources.** https://studionephele.com/ (Check the Gate listing).
