# opensource-finder References

Navigation index for detailed documentation and extended resources.

## Core Documentation

- [GitHub Topics Guide](github-topics-guide.md) - Comprehensive guide to GitHub topic search strategies
- [Evaluation Criteria](evaluation-criteria.md) - Detailed criteria for repository evaluation and selection
- [Workflow Examples](examples-workflow.md) - Extended examples with step-by-step workflows
- [Troubleshooting Guide](troubleshooting.md) - Advanced troubleshooting scenarios and solutions

## Workflow Templates

### Standard Search Workflow
1. **Requirement Analysis** - Parse user input, identify domains and constraints
2. **Topic Generation** - Generate relevant GitHub topic keywords
3. **Topic Browsing** - Visit topic pages, extract repository metadata
4. **Repository Filtering** - Filter by stars, activity, language
5. **README Analysis** - Fetch and analyze README content
6. **Evaluation & Recommendation** - Apply criteria, rank repositories, make recommendations

### Advanced Search Patterns
- **Multiple Domains**: When requirements span multiple technical domains
- **Language-Specific**: When user specifies programming language constraints
- **Maturity Requirements**: When production-readiness is a priority
- **Alternative Discovery**: When primary search yields insufficient results

## GitHub API Integration

### Public API Limits
- **Unauthenticated**: 60 requests per hour per IP
- **Topics API**: No dedicated API, use web scraping via WebFetch
- **Repository API**: Can use GitHub REST API for additional metadata
- **Rate Limit Handling**: Implement exponential backoff and result caching

### WebFetch Patterns
```markdown
# Fetch GitHub topic page
WebFetch to: https://github.com/topics/[topic-name]

# Extract repository cards
Look for: `<article class="border rounded color-border-muted color-bg-subtle">`

# Parse repository metadata
- Repository name: `data-hydro-click` attribute or `<h3>` element
- Description: `<p class="color-fg-muted mb-0">`
- Star count: `data-view-component="true"` with `aria-label` containing "star"
- Language: `<span itemprop="programmingLanguage">`
```

## Evaluation Framework

### Primary Criteria (Weighted)
1. **Relevance to Requirements** (40%) - How well does it solve the user's problem?
2. **Popularity & Adoption** (20%) - Star count, forks, community size
3. **Activity & Maintenance** (20%) - Recent commits, issue responses, releases
4. **Documentation Quality** (10%) - README completeness, examples, API docs
5. **Ease of Use** (10%) - Installation complexity, learning curve

### Secondary Considerations
- License compatibility (MIT, Apache 2.0 preferred)
- Dependencies and transitive dependencies
- Test coverage and CI/CD status
- Security vulnerability history
- Community support (Stack Overflow, Discord, etc.)

## Common Pitfalls

### Topic Selection Pitfalls
- **Too Narrow**: Topic may not exist or have few repositories
- **Too Broad**: Topic may have thousands of unrelated repositories
- **Language Mixing**: Topics often mix multiple programming languages
- **Outdated Topics**: Some topics are no longer actively used

### Repository Evaluation Pitfalls
- **Star Inflation**: Some repositories have artificial star counts
- **Abandoned Projects**: High stars but no recent activity
- **Documentation Gaps**: Good code but poor documentation
- **Over-Engineering**: Complex solutions for simple problems

## Quick Lookup Tables

### Common Domain → Topic Mappings
| Domain | Primary Topics | Alternative Topics |
|--------|---------------|-------------------|
| Web Scraping | web-scraping, scraper | data-extraction, crawler |
| React UI | react-components, ui-library | component-library, design-system |
| CLI Tools | cli-tool, command-line | terminal, shell-tools |
| Image Processing | image-processing, graphics | computer-vision, imagemagick |
| API Client | api-client, rest-client | http-client, sdk |

### GitHub Topic URL Patterns
- Primary: `https://github.com/topics/[kebab-case-name]`
- Alternative: `https://github.com/search?q=topic:[topic-name]`
- Repository: `https://github.com/[owner]/[repo]`
- README: `https://raw.githubusercontent.com/[owner]/[repo]/main/README.md`

## Related Resources

### External Documentation
- [GitHub Topics Documentation](https://docs.github.com/en/get-started/exploring-projects-on-github/finding-ways-to-contribute-to-open-source-on-github/using-topics-to-classify-repositories)
- [GitHub REST API Documentation](https://docs.github.com/en/rest)
- [GitHub Search Syntax](https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories)

### Internal Tools
- WebFetch tool for browsing GitHub web pages
- Pattern matching for HTML extraction
- Rate limit tracking and backoff strategies

## Maintenance Notes

- **Last Updated**: 2025-12-24
- **Coverage**: GitHub topics and public repositories only
- **Limitations**: Does not cover GitLab, Bitbucket, or other platforms
- **Extensibility**: Can be extended with GitHub API authentication for higher limits

---

Return to [SKILL.md](../SKILL.md) for the main skill entry point.