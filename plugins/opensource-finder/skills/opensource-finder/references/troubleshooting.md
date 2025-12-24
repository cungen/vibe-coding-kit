# Troubleshooting Guide

Advanced troubleshooting scenarios and solutions for opensource-finder.

## Common Issues

### Issue 1: Topic Not Found (404 Errors)

**Symptoms**:
- WebFetch returns 404 for topic URL
- "No repositories found" message
- Topic name appears valid but page doesn't exist

**Causes**:
1. Topic doesn't exist on GitHub
2. Typo in topic name (case sensitivity, hyphens)
3. Topic was renamed or removed
4. GitHub API/topic page structure changed

**Solutions**:

**Solution A: Try Alternative Topic Names**
```markdown
Original: "python-web-scraper" → Alternatives:
- "web-scraping" (broader)
- "scraper" (simpler)
- "data-extraction" (related)
- "python-scraping" (different word order)

Check each with WebFetch until one succeeds.
```

**Solution B: Use GitHub Search Instead**
```markdown
If topics don't work, use repository search:
https://github.com/search?q=topic%3Aweb-scraping+language%3Apython

Search pattern: `topic:[topic-name] language:[language]`
```

**Solution C: Find via Known Repository**
```markdown
1. Find one relevant repository manually
2. Check its topics (listed on repository page)
3. Use those topics for further search
```

**Prevention**:
- Always validate topics before deep search
- Have fallback search strategies
- Cache successful topic names for future use

### Issue 2: Rate Limiting (403/429 Errors)

**Symptoms**:
- "API rate limit exceeded" messages
- Requests start failing after initial success
- GitHub returns 403 Forbidden

**Causes**:
1. Unauthenticated requests (60/hour limit)
2. Multiple concurrent searches
3. Too many requests in short period
4. Shared IP address (corporate network)

**Solutions**:

**Solution A: Implement Exponential Backoff**
```markdown
When rate limited:
1. Wait 60 seconds, retry
2. If still limited, wait 5 minutes
3. If still limited, wait 30 minutes
4. Inform user of delay
```

**Solution B: Request Reduction**
```markdown
Optimize search to use fewer requests:
1. Limit to top 10 repositories per topic
2. Fetch READMEs only for top 3 candidates
3. Use repository descriptions instead of full READMEs when possible
4. Cache results for similar queries
```

**Solution C: User Authentication**
```markdown
If user has GitHub token:
1. Ask user to provide GitHub personal access token
2. Use token in requests (if WebFetch supports headers)
3. Higher limit: 5000 requests/hour

Note: Token handling requires security considerations.
```

**Solution D: Staged Retrieval**
```markdown
1. First pass: Basic repository info only
2. Second pass: Detailed info for selected repositories
3. Space out requests with delays
```

**Prevention**:
- Track request counts
- Implement request queuing
- Use conservative defaults (5 repos/topic initially)

### Issue 3: HTML Parsing Failures

**Symptoms**:
- Repository data extraction returns empty results
- Wrong data extracted (e.g., stars count incorrect)
- GitHub page structure changed

**Causes**:
1. GitHub changed HTML/CSS classes
2. Different page layout for certain topics
3. JavaScript-rendered content
4. A/B testing by GitHub

**Solutions**:

**Solution A: Update Selector Patterns**
```markdown
Current patterns (check if still valid):
- Repository cards: `article.border.rounded`
- Repository links: `h3 a[data-hydro-click]`
- Descriptions: `p.color-fg-muted.mb-0`
- Stars: `[aria-label*="star"]`

Test with current topic pages and update as needed.
```

**Solution B: Use Multiple Selector Strategies**
```markdown
Try different selectors:
1. Primary selector (specific classes)
2. Fallback selector (structural patterns)
3. Regex extraction from HTML
4. Text pattern matching
```

**Solution C: Alternative Data Sources**
```markdown
If HTML parsing fails consistently:
1. Use GitHub REST API (rate limited)
2. Use GitHub GraphQL API (more precise)
3. Use libraries.io or other aggregators
4. Manual search with user guidance
```

**Solution D: Graceful Degradation**
```markdown
When parsing fails:
1. Extract what's possible (repository names/links)
2. Inform user of partial results
3. Provide manual search instructions
4. Log failure for future improvement
```

**Prevention**:
- Monitor for parsing failures
- Regular validation of selector patterns
- Keep selectors as generic as possible
- Have multiple independent extraction methods

### Issue 4: No Suitable Repositories Found

**Symptoms**:
- Valid topics but no matching repositories
- Repositories exist but don't meet criteria
- All repositories are archived/abandoned

**Causes**:
1. Niche requirement with few solutions
2. Language/framework constraint too restrictive
3. Quality threshold too high
4. Requirement is too novel

**Solutions**:

**Solution A: Broaden Search Criteria**
```markdown
1. Remove language filter
2. Lower star threshold
3. Include archived repositories
4. Search broader topics
```

**Solution B: Component-Based Search**
```markdown
If no complete solution exists:
1. Search for components that solve parts of the problem
2. Recommend combining multiple libraries
3. Suggest building custom solution with lower-level tools
```

**Solution C: Alternative Platforms**
```markdown
If GitHub has nothing suitable:
1. Search npm, PyPI, RubyGems, etc.
2. Check GitLab, Bitbucket, SourceForge
3. Look for commercial solutions
4. Search academic/research repositories
```

**Solution D: Community Recommendations**
```markdown
1. Search Stack Overflow for recommended libraries
2. Check Reddit communities (r/python, r/javascript)
3. Look at "awesome-*" lists
4. Check framework documentation recommendations
```

**Prevention**:
- Set realistic expectations
- Clarify requirements early
- Have escalation paths for difficult searches

### Issue 5: Inconsistent Repository Data

**Symptoms**:
- Repository descriptions don't match actual functionality
- Stars count seems inflated or inaccurate
- Language detection incorrect
- README misleading or outdated

**Causes**:
1. Repository mis-categorized
2. Stars from unrelated popularity
3. Multi-language repositories mislabeled
4. README not updated with code changes

**Solutions**:

**Solution A: Multi-Source Validation**
```markdown
Cross-check repository data:
1. GitHub topic page data
2. GitHub repository page data
3. README content analysis
4. Source code inspection (if possible)
```

**Solution B: Heuristic Verification**
```markdown
Apply sanity checks:
1. Stars/forks ratio (typically 10:1 to 100:1)
2. Commit frequency consistency
3. Issue response patterns
4. Documentation-code alignment
```

**Solution C: User Verification Step**
```markdown
When uncertain:
1. Present findings with confidence levels
2. Ask user to verify key repositories
3. Provide specific things to check
4. Suggest trying quick examples
```

**Solution D: Focus on Verifiable Data**
```markdown
Prioritize data that can be verified:
1. Last commit date (git history)
2. Release frequency (tags)
3. Contributor count
4. License file presence
```

**Prevention**:
- Weight verifiable data higher
- Flag suspicious patterns
- Educate users on how to evaluate repositories

## Performance Issues

### Slow Searches

**Causes**:
- Too many topics searched
- Too many repositories per topic
- Full README fetching for all candidates
- Network latency

**Optimizations**:
1. **Parallel Processing**: Search multiple topics concurrently
2. **Early Filtering**: Apply language/star filters before README fetch
3. **Pagination Limit**: Only first page of topic results (30 repos)
4. **Caching**: Cache topic pages and repository metadata

### Memory/Resource Usage

**Causes**:
- Large HTML pages stored in memory
- Many concurrent WebFetch requests
- Unbounded result accumulation

**Optimizations**:
1. **Stream Processing**: Process repositories as they're found
2. **Limit Concurrent Requests**: Queue requests with concurrency limit
3. **Clean Up**: Release resources after processing
4. **Result Limiting**: Keep only top N candidates

## Integration Issues

### WebFetch Limitations

**Common Limitations**:
- Cannot handle JavaScript-rendered content
- May not follow redirects correctly
- Header/cookie limitations
- Timeout handling

**Workarounds**:
1. **Simple Pages**: GitHub topic pages are mostly static
2. **Timeout Handling**: Set appropriate timeouts (30-60 seconds)
3. **Error Recovery**: Retry with exponential backoff
4. **Fallback URLs**: Have alternative URL patterns

### Skill Activation Issues

**Symptoms**:
- Skill doesn't trigger when expected
- Skill triggers too often
- Wrong information extracted from user request

**Debugging**:
1. **Check Trigger Phrases**: Verify in SKILL.md frontmatter
2. **Test Examples**: Use exact examples from documentation
3. **Review Context**: Check what triggers skill activation
4. **Boundary Testing**: Test edge cases and boundaries

## User Experience Issues

### Vague or Ambiguous Requirements

**Symptoms**:
- User request unclear
- Multiple possible interpretations
- Missing key constraints

**Resolution Process**:
1. **Ask Clarifying Questions** (1-3 max):
   - "What programming language?"
   - "Desktop or web application?"
   - "Production or prototype use?"
2. **Provide Examples**: Show what good requirements look like
3. **Progressive Refinement**: Start broad, narrow based on initial findings

### Information Overload

**Symptoms**:
- Too many repository options
- Excessive detail in recommendations
- User overwhelmed by choices

**Solutions**:
1. **Progressive Disclosure**:
   - Start with top 3 recommendations
   - Provide "more options" on request
   - Use summaries then details
2. **Decision Support**:
   - Comparison tables
   - "Best for" categories
   - Quick start guides
3. **Action Orientation**:
   - Clear next steps
   - Try-this-first guidance
   - Getting started code snippets

## Advanced Scenarios

### Enterprise/Production Requirements

**Additional Considerations**:
- License compatibility (GPL vs MIT)
- Security audit requirements
- Support/SLA availability
- Long-term maintenance commitment

**Specialized Search Patterns**:
1. **License Filtering**: Focus on permissive licenses
2. **Company Backing**: Look for corporate maintainers
3. **Security History**: Check CVE databases
4. **Enterprise Adoption**: Look for mentions in corporate blogs

### Learning/Educational Context

**Different Priorities**:
- Documentation quality over features
- Simplicity over scalability
- Examples and tutorials
- Community support for learners

**Adapted Search**:
1. **Tutorial-Friendly**: Look for "getting started" guides
2. **Beginner-Oriented**: Simpler APIs, less configuration
3. **Active Communities**: Stack Overflow tags, Discord servers
4. **Educational Resources**: Accompanying books, courses, videos

### Cross-Platform Requirements

**Challenges**:
- Different platform conventions
- Installation complexity varies
- Feature parity across platforms

**Search Strategy**:
1. **Platform-Specific Topics**: `windows`, `macos`, `linux`, `cross-platform`
2. **Installation Methods**: Look for multiple package managers
3. **CI/CD Support**: Check for multi-platform testing
4. **Documentation Sections**: Platform-specific instructions

## Monitoring and Maintenance

### Health Checks

**Regular Validation**:
1. **Topic Validation**: Weekly check of top 20 topics
2. **Selector Validation**: Monthly check of HTML patterns
3. **Rate Limit Monitoring**: Track request success rates
4. **User Feedback**: Collect and analyze search success/failure

### Update Procedures

**When GitHub Changes**:
1. **Immediate**: Fix broken selectors
2. **Short-term**: Update reference documentation
3. **Long-term**: Consider API-based alternatives

**Skill Updates**:
1. **Quarterly**: Review and update examples
2. **Biannually**: Update evaluation criteria
3. **Annually**: Major review of workflows and patterns

## Getting Help

### When to Escalate

**Escalate When**:
- Consistent failures across multiple searches
- GitHub API/structure changes break core functionality
- Security or compliance concerns arise
- User reports critical failures

**Escalation Paths**:
1. **Skill Maintainer**: Review and update SKILL.md
2. **Plugin Developer**: Consider architectural changes
3. **Community**: GitHub issues or discussions
4. **Claude Code Support**: For platform integration issues

### Debugging Tools

**Information to Collect**:
1. **User Request**: Exact input text
2. **Topics Searched**: List of attempted topics
3. **HTTP Responses**: Status codes, error messages
4. **Extracted Data**: What was successfully parsed
5. **Timing Information**: Request durations, delays

**Debug Mode**:
Consider adding debug logging to:
- Show topic selection process
- Display raw extracted data
- Log HTTP request/response details
- Track timing and performance metrics

---

Return to [References Index](index.md) or [SKILL.md](../SKILL.md).