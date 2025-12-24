# Example: Finding a Python Web Scraping Library

This example demonstrates the complete workflow for finding a Python web scraping library using the opensource-finder skill.

## User Request
> "I need a Python library for web scraping that's easy to use and well-documented."

## Step 1: Requirement Analysis

**Parsed Requirements**:
- Primary need: Web scraping functionality
- Language: Python (explicit requirement)
- Secondary needs: Easy to use, well-documented
- Implicit needs: Active maintenance, community support

**Identified Domains**:
1. Web scraping/data extraction
2. Python libraries
3. HTTP clients and HTML parsing

## Step 2: Topic Generation

**Generated Topics**:
1. `web-scraping` - Direct match
2. `scraper` - Alternative term
3. `python-web-scraping` - Language-specific
4. `data-extraction` - Broader category
5. `automation` - Related capability

**Topic URLs**:
- https://github.com/topics/web-scraping
- https://github.com/topics/scraper
- https://github.com/topics/data-extraction

## Step 3: Topic Validation

**Checking Topic Existence**:
- `web-scraping`: ✅ Exists (1,200+ repositories)
- `scraper`: ✅ Exists (800+ repositories)
- `python-web-scraping`: ❌ Not found
- `data-extraction`: ✅ Exists (500+ repositories)
- `automation`: ✅ Exists (3,000+ repositories, too broad)

**Selected Topics for Search**:
1. `web-scraping` (most relevant)
2. `scraper` (alternative)
3. `data-extraction` (broader but related)

## Step 4: Repository Extraction

**From `web-scraping` topic (top 5 by stars)**:
1. `scrapy/scrapy` - 49k stars, Python, active
2. `colly/colly` - 20k stars, Go (wrong language)
3. `microsoft/playwright` - 61k stars, multi-language
4. `psf/requests-html` - 13k stars, Python
5. `hellysmile/fake-useragent` - 3k stars, Python (utility)

**From `scraper` topic (top Python repositories)**:
1. `scrapy/scrapy` - Already found
2. `binux/pyspider` - 16k stars, Python
3. `gaojiuli/toapi` - 3k stars, Python

**Python Repositories Identified**:
1. `scrapy/scrapy` (primary candidate)
2. `psf/requests-html` (secondary candidate)
3. `binux/pyspider` (alternative)
4. `hellysmile/fake-useragent` (utility, not full scraper)

## Step 5: README Analysis

### Scrapy (`scrapy/scrapy`)
**README Highlights**:
- "Fast high-level web crawling & scraping framework"
- Excellent documentation with tutorials
- Active development (last commit: 2 days ago)
- Large community, enterprise use
- Extensible with middlewares and pipelines

**Key Features**:
- Built-in support for handling JavaScript (via Splash)
- CSS and XPath selectors
- Feed exports in multiple formats
- Robust error handling

### requests-html (`psf/requests-html`)
**README Highlights**:
- "HTML Parsing for Humans"
- Built on familiar `requests` library
- Simple synchronous API
- JavaScript support via Pyppeteer

**Considerations**:
- Less active (last commit: 1 year ago)
- Simpler but less feature-rich
- Good for quick scripts

### pyspider (`binux/pyspider`)
**README Highlights**:
- Web-based scraper with dashboard
- Distributed crawling support
- Powerful but more complex

**Considerations**:
- Smaller community
- More complex setup

## Step 6: Evaluation and Scoring

**Scoring (using evaluation criteria)**:

| Criteria | Weight | Scrapy | requests-html | pyspider |
|----------|--------|--------|---------------|----------|
| Relevance | 40% | 38/40 | 32/40 | 30/40 |
| Popularity | 20% | 20/20 | 16/20 | 14/20 |
| Activity | 20% | 18/20 | 12/20 | 14/20 |
| Documentation | 10% | 9/10 | 8/10 | 7/10 |
| Ease of Use | 10% | 7/10 | 9/10 | 6/10 |
| **Total** | **100%** | **92/100** | **77/100** | **71/100** |

## Step 7: Recommendation

### Primary Recommendation: Scrapy

**Score**: 92/100
**Best For**: Production web scraping, complex sites, large-scale projects

**Why Scrapy?**
- Most popular Python web scraping framework
- Excellent documentation with tutorials and examples
- Active maintenance and large community
- Extensible architecture
- Built-in JavaScript handling support

**Getting Started**:
```bash
pip install scrapy
scrapy startproject tutorial
cd tutorial
scrapy crawl example
```

### Alternatives

1. **requests-html** (77/100)
   - **Pros**: Simple, built on familiar requests library, easy to learn
   - **Cons**: Less active development, limited features
   - **Best for**: Quick scripts, simple scraping tasks

2. **pyspider** (71/100)
   - **Pros**: Web UI, distributed crawling, powerful features
   - **Cons**: Smaller community, more complex setup
   - **Best for**: Distributed scraping with web interface

## Step 8: Next Steps

### For New Users
1. **Try Scrapy first**: Follow the official tutorial
2. **Evaluate complexity**: If too complex, try requests-html
3. **Check requirements**: Ensure chosen library meets specific needs

### For Production Use
1. **Review Scrapy documentation thoroughly**
2. **Test with target websites**
3. **Consider scaling requirements**
4. **Evaluate maintenance commitment**

### Learning Resources
- Scrapy Documentation: https://docs.scrapy.org/
- Scrapy Tutorial: https://docs.scrapy.org/en/latest/intro/tutorial.html
- Requests-HTML Documentation: https://docs.python-requests.org/projects/requests-html/en/latest/
- Web Scraping Best Practices: https://www.scrapingbee.com/blog/web-scraping-best-practices/

## Summary

This example demonstrates:
1. How to analyze requirements and generate topics
2. How to validate topics and extract repositories
3. How to evaluate repositories using structured criteria
4. How to present clear recommendations with justification

The workflow can be adapted for other domains by:
- Adjusting topic generation based on problem domain
- Modifying evaluation criteria weights based on priorities
- Tailoring recommendations to user's specific context