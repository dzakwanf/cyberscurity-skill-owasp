# Tech Writing for Accessibility — Reference Guide

Source: [https://developers.google.com/tech-writing/accessibility](https://developers.google.com/tech-writing/accessibility)

## Core Principle

Write documentation that works for everyone—including readers using screen readers, keyboard navigation, magnification, translation tools, or assistive devices.

## Key Guidelines

### 1. Semantic Headings & Structure
- Use headings strictly in order (`#` → `##` → `###`); never skip levels for visual styling.
- Do not use **bold text** as a fake heading—screen readers cannot navigate to bold paragraphs.
- Keep heading titles unique and descriptive so a reader scanning the outline knows what each section covers.

### 2. Descriptive Link Text
- Make link text meaningful out of context (screen readers often list all links on a page).
  - Bad: `To configure TLS, click here.`
  - Good: `See the Transport Layer Security configuration guide.`
- Avoid pasting long raw URLs inline as prose links.

### 3. Images & Diagrams (Alt Text)
- Every informative image needs concise **alt text** describing the meaning or takeaway, not just "diagram" or a filename.
- For complex architecture diagrams, provide a short text summary directly below or nearby.
- Do not rely on **color alone** to convey status or meaning (pair color with labels, icons, or text).

### 4. Accessible Tables
- Use tables for actual tabular data, not page layout.
- Always include a clear header row with descriptive column names.
- Keep tables simple: avoid merged/nested cells when possible.

### 5. Plain, Inclusive Language
- Use short sentences, common words, and active voice.
- Expand acronyms on first use.
- Avoid directional-only instructions ("click the button on the left", "see the green box above"); reference the element's label/name instead.
- Avoid ableist or unnecessarily exclusionary phrasing.

### 6. Code Blocks & Formatting
- Always add a language identifier to fenced code blocks.
- Do not use ASCII art for diagrams or decorative dividers—screen readers read each symbol aloud.
- Use real Markdown lists (`-`, `1.`) instead of manual bullet characters.
