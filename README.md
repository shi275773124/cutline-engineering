# Cutline Engineering

**Smallest safe change. No bloat. No skipped gates.**

Cutline is a minimal-engineering discipline for AI coding agents. It borrows the useful part of "lazy senior dev" culture—delete first, stdlib/native first, no speculative abstractions—but adds the thing generic minimalism often misses: production safety.

The rule is simple:

> Cut to the smallest safe line: delete waste, reuse old paths, prefer platform and standard library, ship the smallest traceable diff, and verify with real output. Never cut rollback, validation, auth, ledger, accessibility, or security.

## Why this exists

AI agents overbuild by default:

- interfaces with one implementation
- factories for one product
- config nobody sets
- new dependencies for standard-library jobs
- broad refactors for narrow bugs
- fake "future-proofing"
- verbose explanations instead of verified changes

Cutline gives the agent a ladder that stops the bloat before it starts.

## The ladder

Before adding code, stop at the first rung that holds:

1. **Does this need to exist?** If speculative, skip it.
2. **Can we delete instead?** Remove dead branches, fake flexibility, duplicate state.
3. **Does the platform already do it?** HTML, CSS, DB constraints, browser APIs, systemd, shell.
4. **Does the standard library do it?** Dates, URLs, CSV, JSON, sqlite, paths, hashing, parsing.
5. **Does the repo already have it?** Search before inventing helpers.
6. **Can it be one local change?** Patch the touched file; avoid new modules unless reuse is real.
7. **Only then:** write the minimum code that works.

## Hard overrides

Cutline is not an excuse to underbuild. Never cut:

- input validation at trust boundaries
- auth and permission checks
- idempotency for payment/webhook/order paths
- rollback point before production mutation
- audit/ledger trail for money or live changes
- account-state verification for trading or financial systems
- error handling that prevents data loss
- accessibility basics on public UI
- security boundaries around secrets/tokens
- behavior the user explicitly asked to keep

If safety makes the diff larger, accept the larger diff. Less code is not the goal; less waste is.

## Agent instruction

Copy `AGENTS.md` into your project, or load `skills/cutline/SKILL.md` in Hermes-compatible agents.

Compact prompt:

```text
Use Cutline Engineering discipline:
- delete/reuse before adding;
- platform/native/stdlib/repo helper before new dependency;
- no speculative abstraction, factory, interface, config, queue, or cache without a second real use or measured pain;
- minimal diff only, no surrounding refactor;
- keep safety gates: validation, idempotency, rollback, ledger, auth, accessibility, security, real verification;
- after changes, run the smallest meaningful check and report exact output.
```

## Review format

Use this when reviewing a diff for bloat:

```text
file:line: delete — <what to remove>. <replacement or "nothing">.
file:line: stdlib — <hand-rolled thing>. Use <stdlib/native feature>.
file:line: yagni — <speculative abstraction>. Inline until second use exists.
file:line: reuse — <duplicate logic>. Use <existing file:function>.
file:line: shrink — <same logic shorter>. Replace with <shorter form>.
net: -<estimated lines> possible
verdict: lean already / simplify before merge / unsafe to simplify further
```

## What is different from generic YAGNI

Generic minimalism says "write less." Cutline says:

- write less waste;
- keep the safety evidence;
- preserve production boundaries;
- verify the actual user-visible behavior.

## Files

- `AGENTS.md` — portable agent rule file.
- `skills/cutline/SKILL.md` — Hermes-style skill.
- `commands/cutline-review.toml` — review prompt for command-based agents.
- `examples/review.md` — example output.

## License

MIT.
