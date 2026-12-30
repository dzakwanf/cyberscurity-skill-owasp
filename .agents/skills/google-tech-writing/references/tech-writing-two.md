# Technical Writing Two — Reference Guide

Source: [https://developers.google.com/tech-writing/two](https://developers.google.com/tech-writing/two)

## 1. Self-Editing

Separate drafting from editing across multiple passes:

1. **First draft**: focus on technical accuracy, completeness, and structure — not perfect wording.
2. **Structural pass**: verify order of sections, prerequisites, scope, and logical transitions.
3. **Sentence-level pass**: tighten wording, convert passive to active voice, check terminology consistency, and fix ambiguous pronouns.
4. **Proofread pass**: read aloud or step away briefly before checking typos, links, formatting, and code blocks.

### Quick Self-Editing Checklist

- Does every heading accurately summarize the section below it?
- Are all acronyms defined on first use?
- Do sequential instructions start with imperative verbs?
- Is there any paragraph longer than ~5 sentences that should become a list or split?
- Are "actually", "simply", "just", "obviously", and "easily" removed? (They alienate readers who get stuck.)

## 2. Organizing Large Documents

- **Choose the right document type** (don't mix them carelessly):
  - *Tutorial*: step-by-step learning experience for beginners.
  - *How-to guide*: practical steps to solve a specific problem.
  - *Reference*: accurate, scannable specification of APIs, flags, or config.
  - *Explanation / Conceptual*: background, architecture, trade-offs, and "why".
- **When to split**: create separate pages when a single document serves different audiences, becomes hard to navigate, or covers unrelated workflows.
- **Navigation**: add a brief table of contents, clear cross-links, and a consistent page template.
- **Progressive disclosure**: lead with the happy path and common use case; move advanced options and edge cases to dedicated sections.

## 3. Illustrations & Technical Diagrams

- **Establish context**: include a "big picture" diagram before zooming into component internals.
- **Control information density**: keep each diagram focused on one question. Split dense diagrams rather than cramming every box and arrow onto one canvas.
- **Guide reader attention**: use visual hierarchy, concise labels, and consistent shapes/colors (do not rely on color alone).
- **Write helpful captions**: explain the takeaway of the figure, not just its title.
- **Keep diagrams maintainable**: prefer text-based diagrams (e.g. Mermaid) when possible so they stay version-controlled and easy to update.

## 4. Creating Sample Code

- **Make samples correct, minimal, and runnable**: strip unrelated boilerplate, keep imports/context clear, and handle errors realistically rather than ignoring them silently.
- **Show expected output** when demonstrating CLI commands, API responses, or data transformations.
- **Use clear, descriptive variable and function names** (avoid cryptic `foo`, `bar`, `x` in educational snippets).
- **Walk through non-obvious lines** with brief inline comments or a short explanation before/after the block.
- **Progress from simple to complex**: show a working minimal example first, then layer options or advanced patterns.
- **Keep security best practices intact**: never embed hardcoded secrets, unsafe string-interpolated SQL, or disabled TLS checks in copy-pasteable examples.

## 5. Using LLMs for Technical Writing

- Use LLMs effectively for:
  - Brainstorming outlines and checking missing topics.
  - Suggesting clearer, more concise rewrites and catching passive voice or jargon.
  - Converting rough notes into structured Markdown tables or lists.
  - Summarizing long specs for different audiences.
- **Always review LLM output critically**:
  - Verify every technical claim, CLI flag, API signature, and code snippet against the actual source of truth.
  - Preserve project-specific terminology and tone.
  - Watch for hallucinated links, outdated syntax, or vague filler prose.
