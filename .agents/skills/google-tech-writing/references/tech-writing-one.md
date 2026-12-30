# Technical Writing One — Reference Guide

Source: [https://developers.google.com/tech-writing/one](https://developers.google.com/tech-writing/one)

## 1. Words & Terminology

- **Define new or unfamiliar terms** once when introducing them; link to a glossary for longer docs.
- **Use terms consistently**: do not call the same concept "widget", "component", and "element" interchangeably in one document.
- **Acronyms**: spell out the full term on first use followed by the acronym in parentheses, e.g. `Application Programming Interface (API)`. Skip only universally known acronyms (HTML, URL, JSON).
- **Avoid ambiguous pronouns**: replace bare `this`, `it`, or `they` with a noun when more than one referent exists.
  - Bad: *Python is interpreted; it is faster than C. This can be confusing.*
  - Good: *Python is interpreted, whereas C is compiled. This difference affects startup time.*
- **Avoid idioms, slang, and culture-specific metaphors** so global readers and translators understand every sentence.

## 2. Active Voice

- **Structure**: `Actor + Action (verb) + Target`.
- Active voice makes responsibility clear and shortens sentences.
  - Passive: *The configuration file is parsed by the server.*
  - Active: *The server parses the configuration file.*
- Use passive voice only when the actor is genuinely unknown, irrelevant, or deliberately omitted.

## 3. Clear Sentences

- **Choose strong verbs** instead of weak "to be" verbs (`is`, `are`, `was`) or nominalizations.
  - Weak: *An error occurs when you make a modification to the key.*
  - Strong: *An error occurs when you modify the key.*
- **Reduce `there is` / `there are` openers**; lead with the real subject.
- **Minimize adjectives and adverbs** unless they convey measurable facts.

## 4. Short Sentences

- **One idea per sentence.** Split compound sentences with multiple clauses.
- Eliminate filler phrases:
  - `in order to` → `to`
  - `due to the fact that` → `because`
  - `at this point in time` → `now`
  - `for the purpose of` → `to` / `for`
- Use lists instead of long comma-separated enumerations in prose.

## 5. Lists & Tables

- **Bulleted lists**: unordered items.
- **Numbered lists**: sequential steps, rankings, or instructions where order matters.
- **Embedded lists**: short inline lists inside a sentence (avoid when > 3 items).
- Keep list items **parallel** in grammar (e.g., all start with an imperative verb).
- **Tables**: use for structured comparisons (parameter/type/description, flag/default/behavior). Keep cell values concise; do not cram paragraphs into cells.

## 6. Paragraphs

- **Write a great opening sentence** that states the main point of the paragraph.
- **Focus each paragraph on a single topic** (typically 3–5 sentences).
- Avoid "walls of text"; add subheadings, lists, or whitespace to help scanners.

## 7. Audience

- Write for a defined reader: **role + existing knowledge + goal**.
- Avoid the **curse of knowledge**: explicitly state assumptions, prerequisites, and context rather than assuming readers share your mental model.
- Match vocabulary and depth to the audience (beginner tutorial vs. expert reference).

## 8. Documents

- **State scope clearly** near the top: what the document covers and what it does *not* cover.
- **State audience and prerequisites** before diving into steps.
- **Establish key points early** (inverted pyramid: summary/TL;DR → core steps/concepts → edge cases/background).
- Organize logically for the reader's workflow, not your codebase's internal history.

## 9. Punctuation (Quick Rules)

- Use the **Oxford (serial) comma** for clarity in lists of three or more items.
- Use **colons** to introduce lists, examples, or explanations.
- Use **em dashes** sparingly for emphasis or short interruptions.
- Avoid run-on sentences joined only by a comma (comma splices); use a period or semicolon instead.

## 10. Markdown Essentials

- Use ATX headings (`#`, `##`, `###`) in strict hierarchical order (do not skip levels).
- Fence code blocks with explicit language tags (` ```bash `, ` ```python `, ` ```json `).
- Use inline code formatting (`` `command` ``) for identifiers, filenames, flags, and literal values.
- Prefer descriptive link text over raw URLs or "click here".
