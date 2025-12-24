# opensource-finder Scripts

Utility scripts for the opensource-finder skill. These scripts demonstrate patterns and workflows for finding open-source solutions on GitHub.

## Available Scripts

### `topic_generator.py`
Python script that generates GitHub topic suggestions from problem descriptions.

**Features**:
- Analyzes problem descriptions to identify domains
- Generates relevant GitHub topic keywords
- Applies kebab-case formatting for GitHub URLs
- Includes synonym expansion and compound topic generation

**Usage**:
```bash
python3 topic_generator.py "I need a Python library for web scraping"

# Output:
# Problem: I need a Python library for web scraping
# Suggested GitHub topics:
# 1. python                    -> https://github.com/topics/python
# 2. python-web-scraping       -> https://github.com/topics/python-web-scraping
# 3. web-scraping              -> https://github.com/topics/web-scraping
# 4. scraper                   -> https://github.com/topics/scraper
# 5. data-extraction           -> https://github.com/topics/data-extraction
```

### `check_topic.sh`
Bash script that checks GitHub topic existence and extracts basic information.

**Features**:
- Validates if a GitHub topic exists
- Extracts approximate repository count from first page
- Shows topic description if available
- Suggests related topics for missing ones

**Usage**:
```bash
./check_topic.sh web-scraping python cli

# Output shows which topics exist and basic statistics
```

**Dependencies**: `curl`

## Integration with opensource-finder Skill

These scripts demonstrate the core patterns used in the skill:

1. **Topic Generation Pattern** (`topic_generator.py`):
   - How to analyze requirements
   - How to map domains to GitHub topics
   - How to format topics for GitHub URLs

2. **Topic Validation Pattern** (`check_topic.sh`):
   - How to check topic existence
   - How to handle missing topics
   - How to suggest alternatives

## Extending the Scripts

### Adding New Domain Mappings
Edit `topic_generator.py` and add to the `DOMAIN_MAPPINGS` dictionary:
```python
'new-domain': ['topic1', 'topic2', 'topic3'],
```

### Adding New Synonyms
Edit `topic_generator.py` and add to the `SYNONYMS` dictionary:
```python
'new-word': ['synonym1', 'synonym2'],
```

### Adding Topic Checks
Edit `check_topic.sh` and add to the `generate_related_topics` function:
```bash
new-topic)
    echo "  • related-topic1"
    echo "  • related-topic2"
    ;;
```

## Testing the Scripts

### Python Script
```bash
# Test with various problem descriptions
python3 topic_generator.py "Need a React component library"
python3 topic_generator.py "Looking for a Go HTTP client"
python3 topic_generator.py "CLI tool for file conversion"
```

### Bash Script
```bash
# Test topic existence
./check_topic.sh react python web-scraping

# Test missing topics
./check_topic.sh nonexistent-topic
```

## Notes

- These are **example scripts** for demonstration purposes
- In production use within Claude Code, the actual implementation uses WebFetch
- The scripts don't handle all edge cases (they're examples)
- Rate limiting is not implemented in these simple examples

## See Also

- [SKILL.md](../SKILL.md) - Main skill documentation
- [References](../references/) - Detailed guides and workflows
- [Examples](../examples/) - Usage examples and templates