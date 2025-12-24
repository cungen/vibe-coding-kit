# Repository Evaluation Criteria

Detailed criteria for evaluating and selecting open-source repositories.

## Evaluation Framework Overview

### Weighted Scoring System
Each repository receives a score from 0-100 based on these weighted criteria:

| Criteria | Weight | Description |
|----------|--------|-------------|
| Relevance | 40% | How well the repository solves the user's specific problem |
| Popularity | 20% | Adoption metrics (stars, forks, community) |
| Activity | 20% | Maintenance and development activity |
| Documentation | 10% | Quality and completeness of documentation |
| Ease of Use | 10% | Installation complexity and learning curve |

### Scoring Scale
- **90-100**: Excellent fit, highly recommended
- **70-89**: Good fit, recommended with minor caveats
- **50-69**: Acceptable fit, consider alternatives
- **30-49**: Poor fit, only if no better options
- **0-29**: Not recommended

## Detailed Criteria

### 1. Relevance (40%)

**Primary Relevance** (25 points)
- **Problem Match**: Does it directly solve the user's stated problem?
- **Feature Coverage**: Does it have the specific features needed?
- **Scope Alignment**: Is it too simple or overly complex for the use case?

**Secondary Relevance** (15 points)
- **Language Match**: Is it in the user's preferred programming language?
- **Platform Compatibility**: Works on user's OS/platform (Windows/macOS/Linux)
- **Integration Ease**: Can be integrated with user's existing stack
- **License Compatibility**: License allows intended use (MIT, Apache 2.0 preferred)

### 2. Popularity (20%)

**Adoption Metrics** (12 points)
- **Star Count**: Relative to similar projects in same domain
  - 10k+: Exceptional adoption
  - 1k-10k: Strong adoption
  - 100-1k: Moderate adoption
  - <100: Limited adoption
- **Fork Count**: Indicates community engagement
- **Watchers**: Shows ongoing interest

**Community Indicators** (8 points)
- **Issue Activity**: Number of open/closed issues (balanced is best)
- **Pull Requests**: Active contribution flow
- **Discussion Forums**: Stack Overflow tags, Discord, Gitter, etc.
- **External Mentions**: Blogs, tutorials, conference talks

### 3. Activity & Maintenance (20%)

**Recent Activity** (10 points)
- **Last Commit**: Within 1 month (excellent), 3 months (good), 6 months (acceptable), >1 year (concerning)
- **Commit Frequency**: Regular commits vs. sporadic bursts
- **Release History**: Regular version releases with changelogs
- **Dependency Updates**: Keeps dependencies current

**Maintenance Quality** (10 points)
- **Issue Response Time**: Maintainers respond to issues within days/weeks
- **Pull Request Merging**: Active review and merging of contributions
- **Issue Resolution**: Issues are actually fixed, not just closed
- **Security Updates**: Prompt response to security vulnerabilities

### 4. Documentation Quality (10%)

**README Quality** (5 points)
- **Clarity**: Clear purpose and usage instructions
- **Examples**: Working code examples for common use cases
- **Installation**: Clear installation instructions for different platforms
- **API Reference**: Well-documented API/configuration options
- **Contributing Guide**: Instructions for contributors

**Additional Documentation** (5 points)
- **Wiki/Guides**: Comprehensive documentation beyond README
- **API Documentation**: Auto-generated or manually written API docs
- **Tutorials**: Step-by-step tutorials for common tasks
- **CHANGELOG**: Clear version history and migration guides
- **FAQ**: Answers to common questions

### 5. Ease of Use (10%)

**Getting Started** (5 points)
- **Installation Simplicity**: Simple package manager install vs. complex build process
- **Dependencies**: Minimal vs. extensive dependency tree
- **Configuration**: Simple configuration vs. complex setup
- **Learning Curve**: Time to first working example

**Developer Experience** (5 points)
- **Code Quality**: Readable, well-structured code
- **Testing**: Comprehensive test suite
- **Debugging**: Good error messages and logging
- **Tooling**: IDE support, CLI tools, utilities

## Special Considerations

### Production Readiness
- **Test Coverage**: >80% coverage is ideal for production use
- **CI/CD Pipeline**: Automated testing and deployment
- **Performance Benchmarks**: Published performance data
- **Security Audits**: Security review or audit history

### Risk Factors (Negative Scoring)
- **Archived Repository**: -20 points
- **Security Vulnerabilities**: -15 points per critical vulnerability
- **Breaking Changes**: -10 points for frequent breaking changes without migration guides
- **Abandoned Issues**: -5 points for many stale issues
- **Complex License**: -5 points for restrictive or unclear licensing

### Niche vs. General Purpose
- **Niche Solutions**: Higher relevance but potentially less maintenance
- **General Purpose**: Broader applicability but potentially more complexity
- **Framework Plugins**: Evaluate parent framework health and compatibility

## Evaluation Process

### Step 1: Initial Screening
1. **Language Filter**: Remove repositories in wrong language (if specified)
2. **Archived Filter**: Remove archived/deprecated repositories
3. **License Check**: Flag incompatible licenses
4. **Star Threshold**: Apply minimum star threshold (e.g., >100 stars)

### Step 2: Detailed Evaluation
1. **Read README**: Understand purpose, features, usage
2. **Check Activity**: Look at commit history, releases, issues
3. **Assess Documentation**: Evaluate documentation completeness
4. **Review Code Structure**: Glance at source organization

### Step 3: Comparative Analysis
1. **Create Comparison Matrix**:
   ```
   | Repository | Relevance | Stars | Activity | Docs | Total |
   |------------|-----------|-------|----------|------|-------|
   | Repo A     | 35/40     | 18/20 | 16/20    | 8/10 | 77/100|
   | Repo B     | 32/40     | 20/20 | 14/20    | 9/10 | 75/100|
   ```
2. **Identify Trade-offs**: "Repo A has better relevance but Repo B has more stars"
3. **Consider User Priorities**: Weight criteria based on user's stated needs

### Step 4: Recommendation Format
1. **Primary Recommendation**: Highest score with justification
2. **Alternative Options**: 2-3 alternatives with pros/cons
3. **Risk Assessment**: Highlight any concerns or limitations
4. **Next Steps**: Suggested actions (try example, read docs, etc.)

## Common Evaluation Scenarios

### Scenario: Production vs. Prototype
- **Production**: Prioritize activity, maintenance, test coverage
- **Prototype**: Prioritize ease of use, quick start, simplicity

### Scenario: Long-term vs. Short-term Use
- **Long-term**: Prioritize maintenance, community, backward compatibility
- **Short-term**: Prioritize immediate functionality, minimal setup

### Scenario: Learning vs. Building
- **Learning**: Prioritize documentation, examples, community support
- **Building**: Prioritize stability, performance, integration

### Scenario: Enterprise vs. Personal Use
- **Enterprise**: Prioritize security, support, licensing
- **Personal**: Prioritize ease of use, features, fun factor

## Automation Opportunities

### Data Sources for Automated Evaluation
1. **GitHub API**: Stars, forks, last commit, issues, languages
2. **Libraries.io**: Dependency health, release frequency
3. **Snyk**: Security vulnerability data
4. **Code Climate**: Code quality metrics
5. **Package Managers**: Download counts, version history

### Heuristics for Quick Evaluation
- **Stars/Time Ratio**: Stars per month since creation
- **Issue Closure Rate**: Closed issues / total issues
- **Commit Diversity**: Number of contributors vs. total commits
- **Release Regularity**: Time between releases

## Repository Comparison Templates

### Simple Comparison Table
```markdown
| Criteria | Repository A | Repository B | Repository C |
|----------|--------------|--------------|--------------|
| **Stars** | 4.2k | 8.7k | 1.5k |
| **Last Commit** | 2 weeks ago | 3 days ago | 6 months ago |
| **Language** | Python | Python | Python |
| **License** | MIT | Apache 2.0 | BSD-3 |
| **Primary Use** | Web scraping | Web scraping | Data extraction |
| **Ease of Use** | Easy | Moderate | Complex |
```

### Recommendation Format
```markdown
## Primary Recommendation: [Repository Name]

**Score**: 87/100
**Best For**: [specific use case]
**Why**: [brief justification]

### Key Strengths
- [Strength 1]
- [Strength 2]
- [Strength 3]

### Considerations
- [Consideration 1]
- [Consideration 2]

### Alternatives
1. **[Alternative 1]** (75/100) - Better for [different use case]
2. **[Alternative 2]** (68/100) - Simpler but less powerful
```

## Continuous Evaluation

### Monitoring Changes
- **Subscribe to Releases**: Watch for major version updates
- **Monitor Issues**: Watch for emerging problems or limitations
- **Track Dependencies**: Watch for dependency vulnerabilities
- **Community Health**: Watch for maintainer activity changes

### Re-evaluation Triggers
- Major version release
- Change in maintainers
- Security vulnerability disclosure
- Significant drop in activity
- User reports problems

---

Return to [References Index](index.md) or [SKILL.md](../SKILL.md).