---
name: find-opensource
description: Find open-source solutions on GitHub for a given problem
argument-hint: "<problem description>"
allowed-tools: ["WebFetch", "WebSearch", "TodoWrite", "AskUserQuestion"]
---

# /find-opensource Command

Find open-source solutions on GitHub based on a problem description.

## Usage

```bash
/find-opensource "I need a Python library for web scraping"
/find-opensource "Looking for a React component library with good accessibility"
/find-opensource "CLI tool for converting images between formats"
```

## What This Command Does

This command initiates the opensource-finder workflow to:
1. Analyze the problem description to identify relevant domains
2. Generate GitHub topic keywords based on the analysis
3. Browse GitHub topics to find relevant repositories
4. Evaluate top repositories based on stars, activity, documentation
5. Recommend the best-fit solution with alternatives

## Workflow Steps

### Step 1: Parse and Analyze Requirements
- Extract key requirements from the problem description
- Identify programming languages, frameworks, or platforms mentioned
- Determine primary use case (production, prototype, learning)
- Note any specific constraints or preferences

### Step 2: Generate GitHub Topics
- Convert requirements into GitHub topic keywords
- Use kebab-case formatting (e.g., "web scraping" → "web-scraping")
- Generate 3-5 relevant topic suggestions
- Create topic URLs: `https://github.com/topics/[topic]`

### Step 3: Validate Topics and Extract Repositories
- Check each topic URL using WebFetch
- Extract repository information from topic pages:
  - Repository name (owner/repo)
  - Description
  - Star count
  - Primary programming language
  - Last updated date (if available)
- Filter repositories by relevance and quality

### Step 4: Analyze Top Repositories
- For top 3-5 repositories, fetch README.md using WebFetch
- Evaluate documentation quality, features, ease of use
- Check activity level (recent commits, issues, releases)
- Assess community size and engagement

### Step 5: Make Recommendations
- Select best-fit repository based on evaluation criteria
- Provide 2-3 alternative options with pros/cons
- Include star counts, descriptions, and links
- Suggest next steps for evaluation or implementation

## Output Format

Provide clear, structured output:

```markdown
## Analysis of: "[Problem Description]"

### Recommended Topics Searched
- `topic-1` (https://github.com/topics/topic-1)
- `topic-2` (https://github.com/topics/topic-2)

### Primary Recommendation: [Repository Name]

**Score**: X/100
**Stars**: X,XXX
**Language**: [Language]
**Last Updated**: [Date]

**Why this is the best fit**:
- [Reason 1]
- [Reason 2]

**Getting Started**:
```bash
[Installation command]
```

**Documentation**: [Link to README or docs]

### Alternative Options

1. **[Alternative 1]** (Score: Y/100)
   - Pros: [Advantages]
   - Cons: [Limitations]
   - Best for: [Specific use case]

2. **[Alternative 2]** (Score: Z/100)
   - Pros: [Advantages]
   - Cons: [Limitations]
   - Best for: [Specific use case]

### Next Steps
1. [Suggested action 1]
2. [Suggested action 2]
3. [Consideration or warning]
```

## Clarification Questions

If the problem description is vague or missing key information, ask 1-3 clarifying questions:

1. **Programming Language**: "What programming language are you using?"
2. **Use Case**: "Is this for production use or prototyping?"
3. **Specific Requirements**: "Do you need any specific features like [feature]?"

Ask questions BEFORE proceeding with the search to ensure relevant results.

## Error Handling

### Rate Limiting
If GitHub rate limits are encountered:
- Inform the user about rate limiting
- Suggest waiting or using fewer topics
- Provide partial results if available

### No Suitable Repositories Found
If no suitable repositories are found:
- Suggest broadening the search criteria
- Recommend alternative search strategies
- Consider component-based solutions (multiple libraries)

### Topic Not Found
If a generated topic doesn't exist:
- Try alternative topic names
- Use broader categories
- Search GitHub directly with different terms

## Integration with opensource-finder Skill

This command leverages the opensource-finder skill for:
- Topic generation patterns
- Repository evaluation criteria
- Workflow best practices
- Troubleshooting strategies

Refer to the skill documentation for detailed patterns and examples.

## Examples

### Example 1: Clear Requirements
**Command**: `/find-opensource "Python library for web scraping"`

**Expected Workflow**:
1. Identify domains: Python, web scraping
2. Generate topics: `web-scraping`, `scraper`, `python-web`
3. Find repositories: Scrapy, requests-html, etc.
4. Recommend: Scrapy as primary, requests-html as alternative

### Example 2: Vague Requirements
**Command**: `/find-opensource "Need authentication solution"`

**Expected Workflow**:
1. Ask clarifying questions:
   - "What programming language/framework?"
   - "Web app, mobile app, or API?"
   - "What authentication methods (OAuth, JWT, etc.)?"
2. Based on answers, proceed with targeted search

### Example 3: Specific Technology Stack
**Command**: `/find-opensource "React state management library"`

**Expected Workflow**:
1. Identify: React, state management
2. Topics: `react-state`, `state-management`, `redux`
3. Repositories: Redux, MobX, Recoil, Zustand
4. Comparative analysis and recommendation

## Tips for Best Results

1. **Be Specific**: Include programming language and use case
2. **Mention Constraints**: Note any platform or license requirements
3. **Provide Context**: Briefly describe what you're building
4. **Use Quotes**: Enclose problem description in quotes for multi-word descriptions

## Related Commands

None currently. This is the primary interface for opensource-finder functionality.

---

**Note**: This command requires internet access to fetch GitHub data. Rate limits apply (60 requests/hour unauthenticated).