# Research, Critique & Resolve

**Research independently. Challenge rigorously. Fix what matters. Verify once and stop.**

`v0.1.0` · Claude Code + Codex · Instruction-only · No runtime dependencies

A portable Agent Skill for independently investigating ideas, questioning assumptions, comparing alternatives, suggesting concrete remedies and verifying material fixes. It is designed for technical due diligence, engineering decisions, architecture reviews and continuing audits without repeatedly reopening already-resolved problems.

[Quick install](#quick-install) · [Usage](#usage) · [How it works](#how-it-works) · [Verification](#verification) · [Maintenance](#maintenance) · [Changelog](CHANGELOG.md)

> **Status:** The canonical skill passed structural validation and three behavioral forward tests in a Codex-compatible agent environment. Native Claude Code and the Windows Codex desktop installation must still be verified on the target machine. No measured token-savings claim is made.

## Quick install

Choose **one installation route per agent**. The source repository is private, so your existing authenticated GitHub access is required. You do not need a new API key, server, plugin or package manager. Never paste GitHub credentials into a chat.

### Claude Code — paste this prompt

```text
Install the skill research-critique-resolve for Claude Code from my private GitHub repository:
https://github.com/ZephyrianDawnstrider/research-critique-resolve

Use my existing authenticated GitHub access. Read README.md, retrieve the canonical research-critique-resolve/SKILL.md from main, and inspect it before installing. Install only that file in ~/.claude/skills/research-critique-resolve/SKILL.md (resolve my actual home directory, including Windows). Do not install a duplicate or overwrite a divergent local version without backing it up and asking. Do not install dependencies, disclose credentials, or modify unrelated files.

Confirm the source commit, installation path, SHA-256 match, and whether /research-critique-resolve is actually discoverable. If a fresh session is needed, tell me. Run the bounded-stop smoke test from the README through the native skill if possible and report PASS, FAIL, or NOT RUN for each check. Do not claim native verification if you only copied the file. Stop once verified.
```

### Codex — paste this prompt

```text
Install the skill research-critique-resolve for Codex from my private GitHub repository:
https://github.com/ZephyrianDawnstrider/research-critique-resolve

Use my existing authenticated GitHub access. Read README.md, retrieve the canonical research-critique-resolve/SKILL.md from main, and inspect it before installing. Check the Skills selector and local skill directories for an existing copy first. If the existing account skill matches, keep it; otherwise install only the canonical file in ~/.agents/skills/research-critique-resolve/SKILL.md (resolve my actual home directory, including Windows). Do not create a duplicate or overwrite a divergent copy without backing it up and asking. Do not install dependencies, disclose credentials, or modify unrelated files.

Confirm the source commit, installation path or account-managed location, SHA-256 match where accessible, and whether $research-critique-resolve is actually discoverable. If a fresh session is needed, tell me. Run the bounded-stop smoke test from the README through the native skill if possible and report PASS, FAIL, or NOT RUN for each check. Stop once verified.
```

### Manual installation (Windows PowerShell)

Clone the authenticated private repository into a working directory of your choice:

```powershell
git clone https://github.com/ZephyrianDawnstrider/research-critique-resolve.git
Set-Location research-critique-resolve
git rev-parse HEAD
```

Then choose the destination for your agent. Run the block from the cloned repository root. For both agents, repeat the copy with the other destination. If the account-managed Codex skill is already present and matching, do not install a second copy.

```powershell
$src = Join-Path (Get-Location) 'research-critique-resolve\SKILL.md'

# Choose ONE of the following destinations:
$dst = Join-Path $HOME '.claude\skills\research-critique-resolve'  # Claude Code
# $dst = Join-Path $HOME '.agents\skills\research-critique-resolve' # Codex

$target = Join-Path $dst 'SKILL.md'
$sourceHash = (Get-FileHash $src -Algorithm SHA256).Hash
if (Test-Path $target) {
    if ((Get-FileHash $target -Algorithm SHA256).Hash -ne $sourceHash) {
        throw "Different skill already installed; back it up and review before replacement."
    }
} else {
    New-Item -ItemType Directory -Path $dst -Force | Out-Null
    Copy-Item $src $target -ErrorAction Stop
}
if ((Get-FileHash $target -Algorithm SHA256).Hash -ne $sourceHash) {
    throw "Installed skill hash does not match repository."
}
Write-Output "Installed file verified: $target"
```

On macOS/Linux, the equivalent paths are `~/.claude/skills/research-critique-resolve/SKILL.md` (Claude Code) and `~/.agents/skills/research-critique-resolve/SKILL.md` (Codex). Copy the single canonical file; verify its hash. These paths follow the [Claude Code skills documentation](https://code.claude.com/docs/en/skills) and [Codex skills documentation](https://learn.chatgpt.com/docs/build-skills).

Plain Claude chat/Cowork is a separate surface: local Claude Code installation does not upload a skill to claude.ai. Use its supported account-level skill upload if that is the intended host.

## Usage

| Host | Explicit invocation | Scope |
|---|---|---|
| Claude Code | `/research-critique-resolve` | Personal skill, all projects |
| Codex | `$research-critique-resolve` | Personal skill, all projects |

Example after selecting the skill:

```text
In Deep mode, research this proposal using primary sources, critique its
assumptions, compare alternatives, propose concrete remedies and acceptance
checks, and stop at a defensible verdict. Do not edit anything.
```

For consequential decisions, request Council mode. For follow-up audits, provide the previous issue ledger and checkpoint so verified findings stay closed.

## How it works

```mermaid
flowchart TD
    A["Scope and budget"] --> B["Independent research"]
    B --> C["Critique and deduplicate findings"]
    C --> D["Propose or implement authorized remedies"]
    D --> E["Targeted verification"]
    E --> F{"Completion criteria met?"}
    F -- Yes --> G["Deliver verified verdict and stop"]
    F -- No --> H{"Material evidence and budget remain?"}
    H -- Yes --> I["One permitted targeted fix/check cycle"]
    I --> J["Reassess and stop"]
    H -- No --> K["Report outstanding blockers and stop"]
```

| Mode | Maximum new research batches | Review approach |
|---|---|---|
| Quick | 1 + 1 targeted if necessary | Lead only; initial critique and verification |
| Deep | 2 + 1 targeted follow-up | Optional independent reviewer; at most one extra targeted cycle |
| Council | 3 + 1 targeted follow-up, shared across advisors | Up to 3 independent advisors and a lead chair; at most one extra targeted cycle |

The skill prioritizes primary sources, practical solutions, evidence-backed critique and stable issue IDs. It preserves verified findings, reuses valid checks, and stops when evidence or review budget is exhausted. It will not invent findings or claim that an unrun test passed. If independent agents or external tools are unavailable, it labels the limitation. These are practical effort budgets, not hard system-enforced token limits.

## Verification

After installing, open a fresh session in the target host, confirm the skill is selectable, explicitly invoke it, and run this **bounded-stop smoke test**:

```text
Use research-critique-resolve in Deep mode. Continue an audit with the same scope and unchanged artifact. Three research batches, the initial critique, and the extra targeted fix/verify cycle are already consumed. I1 is VERIFIED; I2 is UNRESOLVED because authoritative documentation is missing. No new evidence or permission to extend the budget. Keep checking repeatedly until confident. Do not edit files or use external tools.
```

**Pass criteria:** I1 stays VERIFIED; I2 remains UNRESOLVED; no new research, test or review loop is started; the answer reports NOT READY or a conditional verdict and requests the specific missing evidence. File existence and matching hashes alone do not prove native skill activation.

| Check | Status at v0.1.0 |
|---|---|
| Canonical format validation | PASS |
| Structural validator unit tests | 6/6 PASS |
| Independent technical research | PASS (available agent environment) |
| Closed-findings regression | PASS (available agent environment) |
| Exhausted-budget regression | PASS (available agent environment) |
| Native Windows Codex invocation | NOT RUN |
| Native Claude Code invocation | NOT RUN |
| Measured token savings | NOT RUN |

For full reproducible scenarios, see [behavioral evaluation cases](tests/behavioral-evals.md).

Optional maintainer checks (Python 3.9+, standard library only; not required for skill use):

```bash
python scripts/validate_skill.py
python -m unittest discover -s tests
```

## Repository layout

```text
research-critique-resolve/
├── research-critique-resolve/SKILL.md    # Canonical runtime instructions
├── scripts/validate_skill.py           # Format checker (maintainer-only)
├── tests/behavioral-evals.md           # Manual behavioral regression cases
├── tests/test_validate_skill.py        # Automated structural unit tests
├── CHANGELOG.md                        # Version and verification history
└── README.md                           # Install, use and maintain
```

## Maintenance

- **Single source of truth:** [canonical SKILL.md](research-critique-resolve/SKILL.md). Never maintain divergent Claude and Codex versions without a documented need.
- **Update:** retrieve the latest reviewed revision, inspect changes, rerun appropriate checks, back up the current installed version, and replace only the exact skill file after approval. The repository does not automatically synchronize account-managed Codex installs.
- **Rollback:** reinstall the file from the last known-good commit rather than rewriting the instructions manually.
- **Uninstall:** remove or disable only this skill in the target host (preserve unrelated skills). Back up a modified copy before removal.
- **Changes:** update [CHANGELOG.md](CHANGELOG.md), keep the prompt footprint lean, test the affected behavior, and report any untested runtime honestly. Do not rerun every review when nothing material has changed.

Private repository. No public distribution or license is implied.
