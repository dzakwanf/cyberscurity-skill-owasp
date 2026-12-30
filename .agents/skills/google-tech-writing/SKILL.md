---
name: google-tech-writing
description: >-
  Applies Google's Technical Writing guidance (https://developers.google.com/tech-writing)
  when writing, reviewing, editing, or refactoring technical documentation, READMEs,
  API docs, architecture docs, tutorials, code samples, or user-facing error messages.
  Covers Technical Writing One, Technical Writing Two, Writing Helpful Error Messages,
  and Tech Writing for Accessibility.
---

# Google Technical Writing Skill

Distilled from Google's official [Technical Writing](https://developers.google.com/tech-writing) curriculum for software engineers and technical contributors. Use progressive disclosure: open only the reference file that matches the task.

## References

- **Technical Writing One (Foundations)**: [references/tech-writing-one.md](./references/tech-writing-one.md)
  - Terminology, acronyms, active voice, clear/short sentences, lists & tables, paragraphs, audience, document structure, punctuation, Markdown.
- **Technical Writing Two (Intermediate)**: [references/tech-writing-two.md](./references/tech-writing-two.md)
  - Self-editing, organizing large documents, illustrations/diagrams, sample code, using LLMs for documentation.
- **Writing Helpful Error Messages**: [references/error-messages.md](./references/error-messages.md)
  - Root cause, actionable fix, tone, examples, consistency.
- **Tech Writing for Accessibility**: [references/accessibility.md](./references/accessibility.md)
  - Semantic headings, descriptive link text, alt text, accessible tables, plain language.

## Workflow

1. **Identify audience & scope first**
   - Define who the reader is, what they already know, and what task they need to accomplish after reading.
   - Put the most important information, purpose, and prerequisites at the top of the document.

2. **Load only the relevant reference(s)**
   - Prose clarity, READMEs, RFCs, or doc reviews → read [tech-writing-one.md](./references/tech-writing-one.md).
   - Multi-page docs, tutorials, diagrams, or code examples → read [tech-writing-two.md](./references/tech-writing-two.md).
   - API/CLI/UI errors or exceptions → read [error-messages.md](./references/error-messages.md).
   - Public-facing docs, web pages, or inclusive reviews → read [accessibility.md](./references/accessibility.md).

3. **Draft or edit systematically**
   - Prefer **active voice**, strong verbs, and short focused sentences (one idea per sentence).
   - Use **consistent terminology** and expand unfamiliar acronyms on first use.
   - Convert dense prose into bulleted lists (unordered), numbered lists (sequential steps), or tables (comparisons).
   - Keep each paragraph to one topic with a clear opening sentence.
   - Ensure error messages state **what went wrong**, **why**, and **how to fix it** without blaming the user.

4. **Review & verify**
   - Check for ambiguous pronouns ("this", "it", "they"), weak verbs ("is/are/occur"), filler words, and missing prerequisites.
   - Verify Markdown headings are hierarchical, code blocks have language tags, links have descriptive text, and images have concise alt text.
   - For technical edits, verify any runnable commands or code samples included in the documentation.
