# GitHub Topics Guide

Comprehensive guide to finding and using GitHub topics for open-source discovery.

## What Are GitHub Topics?

GitHub topics are labels that repository maintainers can add to their projects to make them discoverable. Topics appear on repository pages and have dedicated landing pages at `https://github.com/topics/[topic-name]`.

### Topic Page Structure
```
Topic Page (https://github.com/topics/[topic-name])
├── Topic description (if available)
├── "Most stars" repositories (default sort)
├── "Newest" repositories (alternative sort)
├── Repository cards with:
│   ├── Repository name (owner/repo)
│   ├── Description
│   ├── Star count
│   ├── Primary language
│   ├── License (sometimes)
│   └️── Last updated (sometimes)
└── Related topics sidebar
```

## Finding Relevant Topics

### Strategy 1: Direct Topic Search
1. **Convert Requirements to Keywords**
   - "Python web scraping" → ["web-scraping", "scraper", "python-web"]
   - "React component library" → ["react-components", "ui-library"]
   - "CLI tool for file conversion" → ["cli-tool", "file-conversion"]

2. **Check Topic Existence**
   ```markdown
   Use WebFetch to check: https://github.com/topics/web-scraping
   - 200 OK: Topic exists
   - 404 Not Found: Try alternative topic name
   ```

3. **Evaluate Topic Quality**
   - **Repository Count**: 100-1000 repositories ideal
   - **Star Distribution**: Look for high-star repositories
   - **Language Mix**: Check if dominant language matches needs

### Strategy 2: Related Topic Discovery
1. **Browse Repository Topics**
   - Find one relevant repository
   - Check its topics (listed on repository page)
   - Follow those topics to discover related ones

2. **Use GitHub Search with Topic Filter**
   ```markdown
   Search pattern: `topic:web-scraping language:python`
   Can be used via WebFetch with URL encoding
   ```

3. **Leverage Topic Relationships**
   - Many topics have "related topics" sidebar
   - Follow chains: "web-scraping" → "data-extraction" → "automation"

## Topic Naming Conventions

### Common Patterns
- **kebab-case**: Most topics use lowercase with hyphens
- **Single Words**: Simple topics like "cli", "api", "docker"
- **Compound Topics**: "react-native", "machine-learning"
- **Language-Specific**: "python-library", "javascript-tool"

### Avoiding Common Pitfalls
- **Plurals**: Try both singular and plural ("scraper" vs "scrapers")
- **Synonyms**: Try multiple terms ("ui" vs "ux" vs "interface")
- **Specificity**: Balance specific vs general ("react-table" vs "table-component")

## Extracting Repository Data from Topic Pages

### HTML Patterns for WebFetch
```html
<!-- Repository card container -->
<article class="border rounded color-border-muted color-bg-subtle" data-testid="repository-card">

<!-- Repository name link -->
<h3 class="f3 color-fg-muted text-normal lh-condensed">
  <a href="/[owner]/[repo]" data-hydro-click='{"event_type":"topic.repository.click",...}'>
    <span class="text-normal">[owner]</span> / <strong class="color-fg-default">[repo]</strong>
  </a>
</h3>

<!-- Description -->
<p class="color-fg-muted mb-0">[description]</p>

<!-- Metadata (stars, language, license) -->
<div class="f6 color-fg-muted mt-2">
  <!-- Star count -->
  <span class="d-inline-block mr-3" data-view-component="true">
    <span aria-label="[X] stars">⭐ [X]</span>
  </span>

  <!-- Primary language -->
  <span itemprop="programmingLanguage">[Language]</span>

  <!-- License (if present) -->
  <span class="d-inline-block ml-0 mr-3">[License]</span>
</div>
```

### Data Extraction Steps
1. **Find All Repository Cards**
   - Select all `<article>` elements with appropriate class
   - Limit to first 20-30 cards (most relevant)

2. **Extract Repository Information**
   - Owner/Repo: Parse from `<h3><a href>` attribute
   - Description: Get from `<p>` element
   - Stars: Extract from `aria-label` or text content
   - Language: Get from `itemprop="programmingLanguage"` span
   - License: Look for license indicator (not always present)

3. **Sort and Filter**
   - Sort by star count (descending)
   - Filter by language if specified
   - Remove archived/deprecated repositories

## Advanced Topic Strategies

### Multi-Topic Search
When a single topic is insufficient:
1. **Search Multiple Topics**
   ```markdown
   Topics: ["web-scraping", "scraper", "data-extraction"]
   Process each topic independently
   Combine results, deduplicate repositories
   ```
2. **Intersection Search**
   ```markdown
   Use GitHub search: `topic:web-scraping topic:python`
   URL: https://github.com/search?q=topic%3Aweb-scraping+topic%3Apython
   ```

### Trending and New Topics
1. **GitHub Trending Pages**
   - `https://github.com/trending` (overall)
   - `https://github.com/trending/[language]` (language-specific)
   - Can reveal emerging topics and tools

2. **Topic Evolution**
   - Some topics become deprecated (e.g., "grunt" → "webpack")
   - New topics emerge with technology shifts
   - Check repository creation dates on topic pages

## Topic Maintenance and Quality

### Signs of Healthy Topics
- **Active Repositories**: Recent commits in top repositories
- **Diverse Projects**: Mix of libraries, tools, examples
- **Clear Purpose**: Topic name accurately describes content
- **Moderate Growth**: Steady addition of new repositories

### Signs of Problematic Topics
- **Stagnant**: No new repositories in months
- **Spammy**: Many low-quality or duplicate repositories
- **Overly Broad**: Too many unrelated projects
- **Language Dominance**: Only one language when multi-language expected

## Practical Examples

### Example: Finding a Python HTTP Client
1. **Initial Topics**: ["http-client", "api-client", "rest-client"]
2. **Check Each**:
   - `http-client`: Mixed languages, good activity
   - `api-client`: More specific, smaller set
   - `rest-client`: Similar to http-client
3. **Add Language Filter**: "python" within topic page
4. **Result**: `http-client` with Python filtering yields requests, httpx, aiohttp

### Example: Finding a Markdown Editor
1. **Initial Topics**: ["markdown-editor", "markdown", "editor"]
2. **Discovery**:
   - `markdown-editor`: Specific but small
   - `markdown`: Too broad (includes parsers, tools, docs)
   - `editor`: Extremely broad
3. **Refine**: Use "markdown-editor" and check related topics
4. **Related**: "wysiwyg", "rich-text-editor", "text-editor"

## Integration with opensource-finder

### Workflow Integration
1. **Topic Generation Phase**
   - Use this guide to generate candidate topics
   - Apply naming conventions and patterns

2. **Topic Validation Phase**
   - Check topic existence and quality
   - Select 3-5 best topics for detailed search

3. **Repository Extraction Phase**
   - Use HTML patterns to extract repository data
   - Apply filters and sorting

### Error Handling
- **Topic Not Found**: Try alternatives, broaden search
- **No Repositories**: Check if topic is empty or deprecated
- **Rate Limited**: Implement exponential backoff
- **HTML Changes**: Update extraction patterns if GitHub changes markup

---

Return to [References Index](index.md) or [SKILL.md](../SKILL.md).