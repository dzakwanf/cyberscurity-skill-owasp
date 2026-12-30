# Writing Helpful Error Messages — Reference Guide

Source: [https://developers.google.com/tech-writing/error-messages](https://developers.google.com/tech-writing/error-messages)

## Core Goal

Help the user understand **what went wrong** and **what to do next** as quickly as possible.

## Anatomy of a Good Error Message

Include these three elements whenever applicable:

1. **The problem** — Clearly state what failed (specific field, file, operation, or constraint).
2. **The cause** — Explain *why* it failed if known and safe to disclose (do not expose secrets, stack traces, or internal paths in user-facing security errors).
3. **The solution** — Give a concrete, actionable next step or valid format example.

## Before & After Examples

| Poor | Better |
| :--- | :--- |
| `Invalid input.` | `Invalid email format. Enter an address like name@example.com.` |
| `Error 500: Something went wrong.` | `Could not save your changes because the server timed out. Try again in a moment.` |
| `Permission denied.` | `You do not have permission to edit project "alpha". Request Editor access from the project owner.` |
| `Syntax error at line 12.` | `Syntax error at line 12: missing closing "}" for the "server" block.` |
| `Bad password.` | `Password must be at least 12 characters long.` |

## Style & Tone Rules

- **Do not blame the user**: avoid "you failed to...", "illegal input", or "wrong value". Describe the condition neutrally.
- **Be concise and specific**: lead with the key fact; cut filler apologies ("Oops!", "Uh oh!", "We're sorry...").
- **Avoid double negatives**: say *Enter a number between 1 and 100*, not *Value cannot be non-numeric or not in range*.
- **Use consistent terminology**: match the exact field names, button labels, and CLI flags shown in the UI/docs.
- **Show examples for format constraints**: dates (`YYYY-MM-DD`), IDs, URLs, or regex-validated inputs.
- **Distinguish severity**: clearly separate `error`, `warning`, and `info` so users know whether an operation stopped or merely needs attention.
- **Include machine-readable context for APIs**: return a stable error code, human-readable message, and optional field/doc link without leaking internals.
