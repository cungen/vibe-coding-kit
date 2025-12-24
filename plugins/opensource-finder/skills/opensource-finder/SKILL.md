---
name: opensource-finder
description: "Find open-source solutions on GitHub: analyze requirements, identify GitHub topics, browse top repositories, and recommend best-fit solutions. Use when user asks to find open-source solutions, needs libraries/tools, searches GitHub for existing solutions, or requests tool recommendations."
---

# opensource-finder Skill

Systematically find open-source solutions on GitHub by analyzing requirements, identifying relevant GitHub topics, browsing top repositories, and recommending the best-fit solutions.

## When to Use This Skill

Trigger when any of these applies:
- User explicitly asks to "find open-source solution" for a problem
- User needs libraries or tools for a specific task (e.g., "need library for...")
- User wants to search GitHub for existing solutions (e.g., "search GitHub for...")
- User asks for tool recommendations (e.g., "recommend tools for...")
- User describes a problem that could be solved with existing open-source tools
- User mentions needing a tool/library but doesn't ask for help finding it
- Conversation involves evaluating multiple implementation approaches

## Not For / Boundaries

- This skill does NOT create new code or implement solutions from scratch
- This skill does NOT browse private repositories or organizations
- This skill does NOT use GitHub API tokens (rate-limited to public API)
- Required inputs: clear problem description or requirements
- Ask 1-3 clarifying questions if requirements are vague

## Quick Reference

### Common Patterns

**Pattern 1: Analyze requirements and identify GitHub topics**
```text
1. Analyze the user's problem to identify relevant domains (e.g., "web scraping" → python, automation, data-extraction)
2. Generate 3-5 GitHub topic keywords (e.g., web-scraping, scraper, data-extraction)
3. Output topic URLs: https://github.com/topics/[topic]
```

**Pattern 2: Browse topic repositories and filter by stars**
```text
1. Visit each topic URL using WebFetch
2. Extract repository names, descriptions, star counts, and primary language
3. Filter to top 10-20 repositories by star count
4. For top 5 repositories, fetch README.md using WebFetch
```

**Pattern 3: Evaluate repository fitness and make recommendations**
```text
1. Analyze README content for: purpose, features, documentation quality
2. Evaluate against user requirements (language, complexity, maintenance)
3. Select best-fit repository (most stars + best match + active maintenance)
4. Provide 2-3 alternative repositories with pros/cons
5. Format output with: repository name, star count, description, and link
```

**Pattern 4: Handle ambiguous or broad requirements**
```text
1. Ask clarifying questions: "What programming language?", "Desktop or web?", "Production or prototype?"
2. Narrow scope before proceeding with search
3. If still too broad, search multiple related topics and compare
```

### Rules & Constraints

- MUST: Use WebFetch to browse GitHub topics and READMEs (no hardcoded data)
- MUST: Respect GitHub's public API rate limits (60 requests/hour unauthenticated)
- MUST: Prioritize repositories with recent commits (within last 6 months)
- SHOULD: Consider repository activity (issues, PRs, releases)
- SHOULD: Filter out archived or deprecated repositories
- NEVER: Recommend repositories with security vulnerabilities or malicious code
- NEVER: Make up repository data - verify with WebFetch

## Examples

### Example 1: Find web scraping library in Python
- Input: "I need a Python library for web scraping that's easy to use"
- Steps:
  1. Identify domains: python, web-scraping, automation
  2. Generate topics: web-scraping, scraper, python-web-scraper
  3. Browse https://github.com/topics/web-scraping and https://github.com/topics/scraper
  4. Filter top Python repositories: BeautifulSoup, Scrapy, requests-html
  5. Fetch READMEs for top 3 repositories
  6. Evaluate: Scrapy (production-grade), BeautifulSoup (simple parsing), requests-html (modern)
  7. Recommend: Scrapy as best-fit, BeautifulSoup as alternative for simplicity
- Expected output / acceptance:
  - Clear recommendation with star counts and descriptions
  - Links to repositories and topic pages
  - Brief comparison of alternatives

### Example 2: Find React component library
- Input: "Looking for a React component library with good accessibility support"
- Steps:
  1. Identify domains: react, ui-components, accessibility
  2. Generate topics: react-components, accessible-components, ui-library
  3. Browse topics and filter React repositories
  4. Check: Material-UI, Chakra UI, Ant Design, React Aria
  5. Fetch READMEs and evaluate accessibility features
  6. Recommend: Chakra UI (built-in accessibility), React Aria (low-level primitives)
- Expected output: Similar format with accessibility-focused evaluation

### Example 3: Find CLI tool for file conversion
- Input: "Need a command-line tool to convert images between formats"
- Steps:
  1. Identify domains: cli, image-processing, conversion
  2. Generate topics: image-conversion, cli-tool, imagemagick
  3. Browse topics and filter active repositories
  4. Find: ImageMagick (convert), ffmpeg (video/images), graphicsmagick
  5. Evaluate complexity vs. features
  6. Recommend: ImageMagick (most comprehensive), with simpler alternatives
- Expected output: Tool recommendations with installation and usage notes

## FAQ

- Q: What if GitHub topics don't exist for my specific need?
  - A: Search for broader topics or use repository search via GitHub's search API patterns
- Q: How do I handle repositories with many stars but no recent activity?
  - A: Consider them "stable" but potentially unmaintained. Mention this as a con.
- Q: What if the best repository is in a language the user doesn't know?
  - A: Mention the language mismatch and suggest alternatives in preferred languages.

## Troubleshooting

- Symptom: WebFetch returns 404 for topic URL
  - Likely causes: Topic doesn't exist or typo in topic name
  - Diagnosis: Try alternative topic names or broader categories
  - Fix: Use GitHub search with "topic:" prefix via WebFetch
- Symptom: Rate limiting (403 errors)
  - Likely causes: Too many requests in short period
  - Diagnosis: Check for "API rate limit exceeded" messages
  - Fix: Wait before making more requests, or suggest user provides GitHub token
- Symptom: README not found or empty
  - Likely causes: Repository has no README or uses non-standard name
  - Diagnosis: Check for README.md, README, or docs/
  - Fix: Use repository description and other metadata for evaluation

## References

- `references/index.md`: navigation and detailed workflows
- `references/github-topics-guide.md`: comprehensive guide to GitHub topic search
- `references/evaluation-criteria.md`: detailed criteria for repository evaluation
- `references/examples-workflow.md`: extended examples with step-by-step workflows
- `references/troubleshooting.md`: advanced troubleshooting scenarios

## Maintenance

- Sources: GitHub public API documentation, real repository analysis patterns
- Last updated: 2025-12-24
- Known limits: Rate limits, topic coverage varies, README quality varies

## Quality Gate

Minimum checks before shipping (see meta-skill `claude-skills` for the full version):

1. `description` is decidable ("what + when") and includes trigger keywords ✓
2. Has "When to Use This Skill" with decidable triggers ✓
3. Has "Not For / Boundaries" to reduce misfires ✓
4. Quick Reference is <= 20 patterns and each is directly usable ✓
5. Has >= 3 reproducible examples (input -> steps -> acceptance) ✓
6. Long content is in `references/` with a navigable `references/index.md` (pending)
7. Uncertain claims include a verification path (no bluffing) ✓
8. No documentation dumps in Quick Reference ✓
9. Reads like an operator's manual, not a knowledge dump ✓