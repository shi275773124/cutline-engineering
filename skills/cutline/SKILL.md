---
name: cutline
description: >
  Use when writing, reviewing, or planning code and the risk is over-engineering, speculative abstractions, unnecessary dependencies, or coding-agent bloat. Enforces smallest safe change: delete/reuse before adding, platform/stdlib/repo helpers first, minimal diff, real checks, and safety gates that override minimalism.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [code-review, yagni, minimal-diff, simplification, engineering-discipline]
    related_skills: [simplify-code, brooks-review, test-driven-development, production-change-execution]
---

# Cutline

## Overview

Cutline is a minimal-engineering discipline for AI coding agents: smallest safe change, no bloat, no skipped gates.

It channels the useful part of lazy senior engineering—delete first, stdlib/native first, no speculative abstractions—but refuses to simplify away production safety. The best code is the code that never needed to exist; the second best is the smallest traceable diff backed by a real check.

## When to Use

Use this skill when the user asks for:

- simplest / minimal / YAGNI implementation
- code review for over-engineering
- reducing dependencies or abstractions
- small web/product/script changes
- worker instructions that should avoid coding-agent bloat

Do not use it to bypass safety in production, payments, auth, trading, funds, gateway, cron, systemd, secrets, or data-loss paths. In those cases, pair with a production/risk skill and keep the gates.

## The Ladder

Before adding code, stop at the first rung that holds:

1. **Does this need to exist?** If speculative, skip it.
2. **Can we delete instead?** Remove dead branches, fake flexibility, duplicate state.
3. **Does the platform already do it?** HTML, CSS, DB constraints, browser APIs, shell, systemd.
4. **Does the standard library do it?** Dates, paths, parsing, caching, CSV, JSON, URL handling, hashing, sqlite.
5. **Does the repo already have it?** Search before creating helpers.
6. **Can it be one local change?** Patch the touched file; avoid new modules unless reuse is real.
7. **Only then:** write the minimum code that works.

## Rules

- No unrequested abstractions.
- No interface/factory/config/queue/cache without a second real use or measured pain.
- No new dependency for what platform, stdlib, or existing repo code handles.
- Minimal diff only; do not refactor surrounding code.
- Delete before adding; reuse before inventing.
- Mark intentional shortcuts with a `cutline:` comment only when they have a known ceiling and upgrade path.

## Hard Overrides

Never cut:

- input validation at trust boundaries
- auth/permission checks
- idempotency for payment/webhook/order paths
- rollback point before production mutation
- audit/ledger trail for money or live changes
- account-state verification for financial/live systems
- error handling that prevents data loss
- accessibility basics on public UI
- security boundaries around secrets/tokens
- behavior explicitly requested by the user

If these make the diff larger, accept the larger diff. Less code is not the goal; less waste is.

## Implementation Report

```text
Done: <one sentence>
Changed: <files>
Verified: <real output>
Skipped: <bloat avoided>; add only if <trigger>
```

## Review Format

```text
file:line: delete — <what to remove>. <replacement or "nothing">.
file:line: stdlib — <hand-rolled thing>. Use <stdlib/native feature>.
file:line: yagni — <speculative abstraction>. Inline until second use exists.
file:line: reuse — <duplicate logic>. Use <existing file:function>.
file:line: shrink — <same logic shorter>. Replace with <shorter form>.
net: -<estimated lines> possible
verdict: lean already / simplify before merge / unsafe to simplify further
```

## Verification Checklist

- [ ] Avoided new dependencies unless clearly necessary.
- [ ] Searched for existing helpers/patterns before adding one.
- [ ] Kept the diff scoped to the user-visible problem.
- [ ] Avoided speculative abstractions/configs.
- [ ] Preserved validation, auth, idempotency, rollback, ledger, accessibility, and security where relevant.
- [ ] Ran a real check and captured output.
- [ ] Stated what was skipped and when to add it later.
