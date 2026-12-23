# Final Passes

Read this helper before the risk and security pass. It holds the three late-run passes `SKILL.md` runs in order after gate remediation: risk and security, cleanup, then readability and supporting material. Use `PROPORTIONALITY.md` for every finding disposition.

## Risk And Security Pass

Run a dedicated risk and security pass after gate remediation loops are complete and before cleanup. Scale it to the target: keep the full security pass for software, data, automation, or operational surfaces, and select applicable safety, privacy, legal, financial, accessibility, reputational, contractual, or execution risks for other targets. Mark irrelevant lenses `N/A`; do not invent risk findings to fill a category.

Prefer a separate sub-agent for this pass when available, especially when the change touches inputs, permissions, storage, shell commands, dependencies, network boundaries, sensitive claims, obligations, user safety, or generated artifacts.

Inspect:
- purpose-level failure, dangerous ambiguity, unsupported claims, misleading presentation, missing ownership, irreversible decisions, and unsafe assumptions
- privacy, accessibility, contractual, compliance, financial, reputational, and operational exposure when relevant
- untrusted input reaching shell commands, SQL, paths, templates, HTML, eval-like APIs, redirects, URLs, dynamic imports, regexes, or deserializers
- authentication, authorization, tenant boundaries, sessions, tokens, and permission checks
- secrets in source, examples, configs, logs, CI, fixtures, generated output, and docs
- dependency changes, install hooks, lockfiles, network calls, CORS, CSRF, webhook validation, SSRF, open redirects, and unsafe defaults
- file operations, destructive commands, cleanup behavior, temp paths, and permissions

(Professional sign-off: see `SKILL.md` Final Passes.)

Classify and disposition confirmed issues through `helpers/PROPORTIONALITY.md`, then patch current blockers and selected proportionate fixes through the Execution Loop rules. Rerun focused checks after patches. If a risk cannot be resolved inside scope, report it with severity, evidence, impact, disposition, and the safest next action.

## Cleanup Gate

(Scope: `SKILL.md` Final Passes.) Inspect immediate owners and consumers when needed to judge a concrete candidate, but restrict edits to the task-owned surface unless an adjacent correction is required for correctness or safety. Report other worthwhile cleanup without silently expanding scope.

Ask what current requirement, reachable state, demonstrated failure or risk, stable domain concept or boundary, demonstrated reuse, or supported external or persisted contract pays for each added or materially changed layer, guard, fallback, helper, abstraction, configuration surface, compatibility path, or test. Justification alone does not prove placement: keep each responsibility at its narrowest conventional owner, and retain duplicate defense-in-depth only when it protects a distinct boundary or invariant lifetime.

Remove speculative or unsupported machinery that makes the current solution harder to follow, including impossible-state handling, imagined reuse, inactive compatibility paths, and tests that lock only private structure, incidental call order, or temporary implementation detail. Preserve authentication, authorization, trust-boundary validation, escaping, data-integrity checks, meaningful error handling and observability, supported or migration-required compatibility, durable behavioral coverage, and abstractions that name a real concept or protect a meaningful boundary. Fewer lines are not automatically simpler, and one use alone is not a deletion rule.

Route material cleanup fixes through the Execution Loop, rerun every affected check, and repeat until no material in-scope excess remains. If cleanup materially changes the Roast-reviewed target, follow the existing focused or whole-target Roast rerun rule before the final Evidence Gate sweep.

## Readability And Supporting Material

Do a focused readability sweep after gate remediation loops, the final risk and security pass, and cleanup are stable. Review the target plus its comments, annotations, rationale, instructions, labels, examples, citations, and supporting material as applicable. Reconcile final wording and presentation locally.

Keep good comments:
- explain tricky algorithms, unusual constraints, compatibility requirements, security decisions, and non-obvious failure handling
- document strange behavior that must remain strange because of an external contract or platform limitation
- clarify test fixtures when the fixture shape is not self-evident

Remove or rewrite bad comments:
- comments that merely restate the next line of code
- stale TODOs, outdated warnings, misleading rationale, commented-out code, and apology comments
- docs that describe old behavior, old commands, old flags, old config, or removed files

For non-code targets, also remove stale headings, repeated passages, unexplained jargon, contradictory labels, hidden assumptions, unresolved redlines, and layout or presentation residue. Update supporting material only when the work source or target rules require it. Keep it close to the source of truth.
