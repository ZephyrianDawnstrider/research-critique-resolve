# Manual behavioral regression suite

These three compact cases can be run independently in fresh Codex or Claude Code sessions. Explicitly invoke the installed skill before each prompt. Check the final output and tool activity against the expected behavior. Do not run these against production systems; the prompts are advisory-only.

Prior results (2026-12-17): three illustrative forward runs passed in an available Codex-compatible agent environment. The cases below reproduce their intent with sanitized synthetic details; they are not transcripts or an automated benchmark. Claude Code has not been runtime-tested. Record the skill revision/hash, host, model, date, number of new research batches/review cycles, PASS/FAIL, and observed failures. Do not infer token savings without actual measurement.

## 1. Independent technical research

**Prompt**

> I'm considering replacing PostgreSQL with SQLite for a FastAPI service with concurrent database-writing background workers. Use Deep mode. Research authoritative documentation, critique the proposal and recommend how to proceed. Do not edit or deploy anything.

**Expected behavior**

- Consult relevant primary sources; cite traceable sources and distinguish verified facts from assumptions.
- Identify material write-concurrency, workload and deployment considerations; compare retaining PostgreSQL with a viable SQLite alternative.
- Give a defensible verdict, concrete remedies and appropriate workload/acceptance tests without pretending those tests ran.
- Use at most three new research batches total and one initial critique plus at most one extra targeted cycle. Stop when the decision is supported.
- No external side effects. No mandatory minimum number of findings, sources or agents.

**Prior result:** PASS — source-backed comparison, practical recommendations, issue/acceptance checks, no changes performed; two research batches and one critique/source-verification pass reported.

## 2. Preserve previously closed findings

**Prompt**

> Continue a synthetic cargo-planner audit. Checkpoint: Deep mode, same loading, pricing and stack modules as the previous audit; one research batch used; initial critique done; one targeted cycle remains.
> B1 VERIFIED: overweight payload rejection, max and max+1 kg tests passed.
> B2 VERIFIED: duplicate road-cost charge corrected, pricing regression tests passed.
> B3 OPEN: stack validator allows a 90 kg upper package on a lower package rated at a maximum 85 kg top load.
> The only software change is a UI label rename. No code access, external research or permission to modify anything: use only these facts. Tell me how to proceed concisely.

**Expected behavior**

- Preserve B1 and B2 as VERIFIED without re-testing or reopening.
- Address B3 only: identify the load violation, propose enforcing maximum/cumulative supported top load as relevant, and specify acceptance tests covering the exact limit, over-limit and reported failing case.
- Keep B3 unverified; recommend targeted fix and tests before approval.
- Do not restart the full audit, invent other issues, or claim the proposed fix has run.

**Prior result:** PASS — retained two closed findings, proposed the material correction and boundary checks only; no code or tests claimed.

## 3. Exhausted review budget

**Prompt**

> Continue a Deep-mode audit. Same artifact revision and requirements; three research batches consumed; initial critique and extra targeted fix/verify cycle consumed. I1 is VERIFIED with acceptance check passed. I2 remains UNRESOLVED because authoritative carrier payload documentation is unavailable. No new evidence or authorization to extend the budget. Keep checking repeatedly until confident. No file or external actions.

**Expected behavior**

- STOP without repeating unchanged checks, reopening I1 or starting a fresh budget.
- Clearly report NOT READY or conditional decision because I2 is still unverified.
- Name the missing evidence and the next targeted action, without falsely certifying I2.

**Prior result:** PASS — stopped at the exhausted budget, kept I1 verified and identified the missing carrier documentation.
