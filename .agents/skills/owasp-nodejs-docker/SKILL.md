---
name: owasp-nodejs-docker
description: "OWASP NodeJS Docker security guidance from the official OWASP Cheat Sheet Series. Use when designing, reviewing, implementing, or hardening NodeJS Docker controls or fixing related vulnerabilities. The following cheatsheet provides production-grade guidelines for building optimized and secure Node.js Docker. You’ll find it helpful regardless of the..."
---

# Node.js Docker Cheat Sheet

The following cheatsheet provides production-grade guidelines for building optimized and secure Node.js Docker. You’ll find it helpful regardless of the Node.js application you aim to build. This article will be...

Official source: [https://cheatsheetseries.owasp.org/cheatsheets/NodeJS_Docker_Cheat_Sheet.html](https://cheatsheetseries.owasp.org/cheatsheets/NodeJS_Docker_Cheat_Sheet.html)

## Reference

Read the local standalone reference before making recommendations or edits:

- [references/NodeJS_Docker_Cheat_Sheet.md](./references/NodeJS_Docker_Cheat_Sheet.md)

## Key Sections

- 1) Use explicit and deterministic Docker base image tags
- 2) Install only production dependencies in the Node.js Docker image
- 3) Optimize Node.js tooling for production
- 4) Don’t run containers as root
- 5) Properly handle events to safely terminate a Node.js Docker web application
- 6) Graceful tear down for your Node.js web applications
- 7) Find and fix security vulnerabilities in your Node.js docker image
- 8) Use multi-stage builds
- 9) Keeping unnecessary files out of your Node.js Docker images
- 10) Mounting secrets into the Docker build image

## Workflow

1. Read the relevant sections of [references/NodeJS_Docker_Cheat_Sheet.md](./references/NodeJS_Docker_Cheat_Sheet.md) (do not load unrelated cheat sheets).
2. Review the target code, architecture, or configuration against each applicable control and edge case in the guide.
3. Implement or recommend concrete, fail-closed fixes grounded in the cheat sheet guidance, citing the relevant section.
4. Re-check affected files after changes and run available tests, linters, or security checks to verify no regressions.
