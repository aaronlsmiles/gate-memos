# Gate memo template

Two one-page memos per decision. The feasibility memo is written before the build; the Go/No-Go memo at the gate. Each fits one A4 page (about 350 and 400 words). Copy this file, fill every field, and write "n/a, because …" where a field does not apply. Never leave a field blank.

Rules:
- Every statement comes from a record that existed on the date shown. Anything written later is marked "(added <date>)".
- Each figure carries the date it became known. A threshold set at the gate and a result measured later are never shown as one.
- Sources name public records only. Private records may be quoted with their date, but not linked.
- Say who decided and who rated. Name AI raters and AI reviewers as AI.
- If a rule was changed after results were seen, say so, and say when.

---

```yaml
project: <public name>
memo: feasibility
gate: <gate name>
filed: <date the decision was asked for>
written: <date this memo was written>
```

# <Project>: feasibility memo

**Question.** <The one question the build must answer.>

**Why now.** <What made this worth testing at that moment.>

**Sandbox.** In scope: <what the test includes>. Out of scope: <what it leaves out on purpose>.

**Validation window.** <days>, £<cap>, <stop line if the money runs out>.

**Benchmarks** (threshold set on <date>):

| Benchmark | Threshold |
|---|---|
| Latency | <threshold, or n/a, because …> |
| Cost per usable result | <…> |
| Feasibility | <…> |
| Friction for the person using it | <…> |
| Novelty | <…> |

**Kill rule** (set on <date>): "<verbatim>".

**Decision asked for.** <Go, stop, or what else, and by whom.>

**Sources.** <public records only>

---

```yaml
project: <public name>
memo: go-no-go
gate: <gate name>
decision: <Go | Stop | Pause | Pivot>
decided: <date>
decided_by: <who>
measured: <before any measurement | against measured thresholds>
written: <date this memo was written>
```

# <Project>: Go/No-Go memo

**Decision.** <Go / Stop / Pause / Pivot> at <gate> on <date>, by <who>.

**Against the benchmarks:**

| Benchmark | Threshold (set <date>) | Measured (known <date>) | Met? |
|---|---|---|---|
| <…> | <…> | <…> | <…> |

**Spent so far.** £<…> (as of <date>).

**What going on would have cost.** <£, days, from the plan as filed>.

**What stopping saved, or what going on bought.** <…>

**Where the rule was bent.** <What changed after results were seen, when, and where it was said; or "Nowhere.">

**What was learned.** <…>

**Known later.** <Facts recorded after the decision, each with its date.>

**Sources.** <public records only>
