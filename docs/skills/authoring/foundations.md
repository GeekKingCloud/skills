# Skill Authoring Foundations

Read this when creating a skill or changing its entry point, frontmatter, prose, table formatting, or output contract.

## Core principles

- Keep every skill easy to scan and easy to execute.
- Prefer concrete instructions over abstract advice.
- Separate facts, guesses, and recommended next steps.
- Keep examples realistic and aligned with the actual workflow.
- Stay agent agnostic. Skills should not depend on a specific named product or model.

## Naming and layout

Before naming or laying out a skill, read [the structure rules](../repository/layout.md#structure-rules): kebab-case folder matching frontmatter `name`, root `SKILL.md` with `name` and `description` as the portable contract, reserved root folders, support folders, optional `examples/`, no client metadata, and no empty scaffolding.

## Required `SKILL.md` pieces

Every `SKILL.md` should include:

1. YAML frontmatter with at least:
   - `name`
   - `description`
2. A clear title.
3. A short explanation of when to use the skill.
4. Concrete execution guidance.
5. Any quality bar, checklist, or template needed to apply the skill reliably.

## Frontmatter guidance

- `name` should be short and stable.
- `description` should front-load trigger words, task intent, important boundaries, and intended outcome in plain language.
- Keep descriptions brief but not lossy; do not remove context that affects correct skill selection.
- Keep descriptions vendor-neutral and reusable across tools and environments.

Illustrative example (not a skill in this repository):

```md
---
name: changelog-draft
description: Use when release notes are needed from merged changes; group them by impact, flag breaking changes, and draft an entry without publishing it.
---
```

## Writing style

- Use direct, imperative language.
- Prefer short sections with descriptive headings.
- Optimize for the next reader to act quickly without extra interpretation.
- Make uncertainty explicit.
- Use templates only when they improve consistency. Do not create a `templates/` folder for a skill that has no reusable output skeleton.

## Markdown tables

- Treat each contiguous table as a grid and pad every cell so the unescaped `|` delimiters form straight vertical columns in the Markdown source.
- Compute widths from the widest cell in each column and reflow the whole table when any cell changes; do not align rows individually by eye.
- Keep one space between each delimiter and its cell content, and extend separator-row dashes to the same source width while preserving alignment colons.
- Escape a literal pipe inside a cell as `\|` so it does not split the table.
- Apply this source alignment to tables in root documentation, skill entry points, helpers, references, templates, and examples.

## Output quality

Every skill must define enough output rules for a coding agent to produce useful work without generic filler.

At minimum, each skill should make clear:

- the expected final-output shape, directly or through a template
- what evidence, verification, or uncertainty must be reported
- when the coding agent should stop, refuse, or ask for more context
- how to avoid unsupported sections, placeholders, or boilerplate
- what belongs in the skill instructions versus a template, helper, context file, or example

If a skill has multiple output modes, keep the main path clear in `SKILL.md` and move reusable variants into support files.
