# Research, Critique & Resolve

A portable, instruction-only agent skill for independently investigating ideas, challenging assumptions, improving solutions, verifying material fixes and stopping without redundant review.

**One canonical file:** [research-critique-resolve/SKILL.md](research-critique-resolve/SKILL.md). No server, scripts, plugins, API keys or third-party dependencies are required to run the skill itself. It uses the host's available research, workspace, test and delegation tools.

## Modes

| Mode | New research batches (maximum) | Review approach |
|---|---|---|
| Quick | 1 + 1 targeted if materially needed | Lead only; initial critique and verification |
| Deep | 2 + 1 targeted follow-up | Optional independent reviewer; at most one additional targeted cycle |
| Council | 3 + 1 targeted follow-up | Up to 3 independent advisors and lead as chair; at most one additional targeted cycle |

These are effort budgets, not enforceable token limits. The skill stops early on sufficient evidence, preserves verified findings and existing checks, and reports unresolved issues or permission blockers rather than repeating them.

## Install on Windows

Clone this private repository using your authenticated GitHub account (or download its source and extract it), then open PowerShell in its root. If the skill is already visible in Codex, use that copy instead of installing a duplicate. To install locally in either product, copy only the canonical skill file.

**Codex global skill directory:**

```powershell
$src = Join-Path (Get-Location) 'research-critique-resolve\SKILL.md'
$dst = Join-Path $HOME '.agents\skills\research-critique-resolve'
New-Item -ItemType Directory -Path $dst -Force | Out-Null
Copy-Item $src (Join-Path $dst 'SKILL.md') -ErrorAction Stop
Get-FileHash $src, (Join-Path $dst 'SKILL.md') -Algorithm SHA256
```

**Claude Code global skill directory:**

```powershell
$src = Join-Path (Get-Location) 'research-critique-resolve\SKILL.md'
$dst = Join-Path $HOME '.claude\skills\research-critique-resolve'
New-Item -ItemType Directory -Path $dst -Force | Out-Null
Copy-Item $src (Join-Path $dst 'SKILL.md') -ErrorAction Stop
Get-FileHash $src, (Join-Path $dst 'SKILL.md') -Algorithm SHA256
```

Both hash values should match. Before updating an existing local copy, keep a backup of its current contents if you have customized it. Avoid having multiple skill copies in a single product's search paths. If the desktop app doesn't show an account-managed skill yet, refresh its Skills page and confirm the correct account.

## Use

**Codex:** type `$research-critique-resolve` in the composer and select it.

**Claude Code:** type `/research-critique-resolve`.

Example request after invocation:

> In Deep mode, research this proposal using primary sources, critique its assumptions, compare alternatives, give me concrete remedies and acceptance checks, then stop at a defensible verdict. Do not edit anything.

For repeat reviews, retain the skill's compact issue ledger and checkpoint in an authorized project record or the previous response. Provide that checkpoint to subsequent sessions; do not reset the budget for an unchanged scope.

## Maintain and verify

- Treat the canonical skill as the source of truth. Review updates before copying them into each product; this repository does not automatically synchronize the installed account skill.
- Update the [changelog](CHANGELOG.md) when behavior changes.
- Optional structural checks for maintainers (Python 3.9+, standard library only):

```powershell
python scripts/validate_skill.py
python -m unittest discover -s tests
```

- Re-run the [manual behavior cases](tests/behavioral-evals.md) on a fresh chat in each target runtime before approving substantial changes. A structural check cannot establish model compliance.
- Roll back by selecting an earlier known-good Git revision of the canonical file and reinstalling that file.

Release 0.1.0 was format-validated and forward-tested in an available Codex-compatible agent environment. Native Claude Code execution and real token consumption have not been measured. See [behavioral-evals.md](tests/behavioral-evals.md) for results and limits.

Private repository; no public distribution or license is implied.
