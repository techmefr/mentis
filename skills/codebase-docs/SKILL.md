---
name: codebase-docs
description: "Use when a project opts into a docs/ folder and you finish a change, onboard someone, or must know what a diff touches: keep short architecture, design and pr pages current, with a commit stamp that makes staleness checkable."
---

# codebase-docs

Cross-cutting step at `finish` (step 10 of `WORKFLOW.md`), plus on demand for onboarding and diff impact. The map of a codebase lives in the repo next to the code and moves in the same MR.

## When
- **Opt-in per project.** The project has a `docs/` folder, or the operator asked for one. A repo that forbids prose docs (a team rule against prose docs) never triggers this block on its own.
- At `finish`, when the change touched structure: a module, a layer, an entry point, a business flow, a decision.
- On demand: onboarding a person or an agent, or asking what a pending diff reaches.

## Steps

### 1. The three pages
| Page | Holds | Rewritten |
|---|---|---|
| `docs/architecture.md` | layers, modules, entry points, business domains and their flows, one line each | when structure changes |
| `docs/design.md` | decisions still in force and why, one entry per decision, newest first | when a decision is taken or reversed |
| `docs/pr.md` | the pending change: what it touches, what it reaches, what to review first | every MR, overwritten, never accumulated |

Each page stays under one screen of prose per section. A page that grows past that is split by module (`docs/architecture/<module>.md`), not lengthened.

### 2. The stamp
Every page opens with a stamp:

```
verified_at: <commit sha>
covers: <paths or globs the page describes>
```

Staleness is then a command, not a judgement: `git diff --name-only <verified_at>..HEAD -- <covers>`. Empty output means current. Any line means the page is stale for exactly those files.

### 3. Update at `finish`
1. List the files the MR changed and match them against each page's `covers`.
2. For every stale page, re-read only the changed files and rewrite only the affected sections. A formatting-only or generated-only change updates nothing and costs nothing.
3. Write `pr.md` last, from the diff: the modules touched, the callers and flows the change reaches, the first thing a reviewer should open.
4. Move `verified_at` to the new `HEAD` after the edits, never before. A page whose stamp moved without its body moving is the failure this step exists to prevent.

### 4. Check at use
Before trusting a page, run the staleness command of step 2. A stale page is refreshed for the changed files first, then used. This catches edits made outside an agent.

### 5. Onboarding and diff impact on demand
- **Onboarding**: read `architecture.md` in order, then `design.md`, then open the entry points it names. The reading order is the tour; it is never stored as a separate page.
- **Diff impact**: match the diff against `covers`, follow the flows in `architecture.md` that mention those paths, and report the reached modules with the evidence line for each.

## Output / checkpoint
`docs/architecture.md`, `docs/design.md` and `docs/pr.md` exist with a stamp equal to `HEAD`, in the same MR as the code. Checkpoint: `docs_current`, written at `finish`.

## Guardrails
- Never create `docs/` in a project that did not opt in.
- Never copy what the code states plainly; a page names the thing and points at the path, it does not paraphrase it (`handoff` rule: reference, never duplicate).
- Never move `verified_at` without having re-read the files it covers.
- `pr.md` is overwritten per MR. If it reads like a changelog, it has accumulated.
- A claim in a page that no path supports is marked unconfirmed, not asserted.
- No tool is required. A repo with no tooling clears every step with `git` and direct reading.

## Origin
Idea taken from Understand Anything (MIT): a map of layers, business domains and flows for onboarding, an impact view of a pending diff, and an incremental update that only reprocesses changed files and writes its freshness marker last. Rewritten here without its tree-sitter pipeline, its JSON graph or any plugin: the structural part is replaced by a commit stamp and `git diff`, the semantic part by short pages the agent maintains. Rule B: nothing installed, nothing depended on.
