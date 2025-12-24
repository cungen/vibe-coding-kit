# opensource-finder Plugin for Claude Code

A plugin that helps developers find open-source solutions on GitHub by analyzing requirements, identifying relevant GitHub topics, and recommending the best-fit repositories.

## Features

### 🎯 Smart Requirement Analysis
- Parses problem descriptions to identify domains and constraints
- Generates relevant GitHub topic keywords
- Adapts search based on programming language, framework, and use case

### 🔍 Automated GitHub Exploration
- Browses GitHub topic pages (`https://github.com/topics/...`)
- Extracts repository metadata (stars, language, activity)
- Fetches and analyzes README content
- Evaluates repository fitness using weighted criteria

### 🏆 Intelligent Recommendations
- Scores repositories based on relevance, popularity, activity, documentation, and ease of use
- Provides primary recommendation with detailed justification
- Suggests 2-3 alternative options with pros/cons
- Includes actionable next steps and getting started guides

### 🤖 Proactive Assistance
- **opensource-suggester agent**: Monitors conversations and suggests when to search for existing solutions
- Helps avoid reinventing the wheel by identifying opportunities to use proven open-source tools

## Components

### 1. `opensource-finder` Skill
**Location**: `skills/opensource-finder/`

Core knowledge base for finding open-source solutions:
- Detailed workflows for requirement analysis and topic generation
- Repository evaluation criteria and scoring system
- Troubleshooting guides and best practices
- Example scripts and reference documentation

**Trigger Phrases**:
- "find open-source solution"
- "need library for..."
- "search GitHub for..."
- "recommend tools for..."

### 2. `/find-opensource` Command
**Location**: `commands/find-opensource.md`

User-initiated search command:
```bash
/find-opensource "Python library for web scraping"
/find-opensource "React component library with accessibility support"
/find-opensource "CLI tool for image conversion"
```

**Features**:
- Accepts problem description as argument
- Follows complete search workflow
- Provides structured recommendations
- Handles rate limiting and errors gracefully

### 3. `opensource-suggester` Agent
**Location**: `agents/opensource-suggester.md`

Proactive agent that suggests when to search for existing solutions:

**Triggers when**:
- User mentions building something from scratch that has existing solutions
- User describes a problem with well-known open-source solutions
- Conversation involves evaluating implementation approaches
- User needs common functionality without asking for library recommendations

**Behavior**:
- Politely interrupts to suggest searching
- Explains benefits of using existing tools
- Offers specific search suggestions
- Respects user's choice to build from scratch

## Installation

### Local Development Testing
```bash
# Clone or create the plugin
git clone <repository> ~/workspace/vibe-coding-kit

# Test with Claude Code
cc --plugin-dir ~/workspace/vibe-coding-kit

# Or copy to .claude-plugin directory
cp -r ~/workspace/vibe-coding-kit ~/.claude-plugin/opensource-finder
```

### Marketplace Installation (Future)
```bash
# When published to Claude Code marketplace
cc --install-plugin opensource-finder
```

## Usage Examples

### Example 1: Finding a Web Scraping Library
```bash
/find-opensource "I need a Python library for web scraping that's easy to use"
```

**Expected Workflow**:
1. Analyzes: Python, web scraping, ease of use
2. Generates topics: `web-scraping`, `scraper`, `python-web`
3. Finds repositories: Scrapy, requests-html, pyspider
4. Recommends: Scrapy (primary), requests-html (alternative)

### Example 2: Proactive Agent Suggestion
**User**: "I'm building a CSV parser from scratch for my Python project."

**Agent Response**:
```
**🔍 Open Source Finder**: I noticed you're building a CSV parser. Have you considered searching for existing open-source solutions?

**Benefits**:
- Save development time (CSV parsing is complex with edge cases)
- Leverage community support and bug fixes
- Get well-tested, documented code

**I can help you search for**:
1. "Python CSV parsing libraries" - Comprehensive solutions
2. "pandas CSV reading" - If you need data analysis features

**Your Options**:
1. 🔎 Search now: `/find-opensource "Python CSV parsing library"`
2. 📊 Detailed analysis: I'll use the opensource-finder skill
3. 🛠️ Build from scratch: I'll support your custom implementation
```

### Example 3: Framework-Specific Search
```bash
/find-opensource "React state management library with TypeScript support"
```

**Expected Results**:
- Topics: `react-state`, `state-management`, `redux`
- Repositories: Redux Toolkit, MobX, Recoil, Zustand
- Comparative analysis with TypeScript support evaluation

## How It Works

### Search Workflow
1. **Requirement Analysis** → Parse problem, identify domains and constraints
2. **Topic Generation** → Generate GitHub topic keywords (kebab-case)
3. **Topic Validation** → Check which topics exist via WebFetch
4. **Repository Extraction** → Extract top repositories from topic pages
5. **README Analysis** → Fetch and evaluate README content
6. **Evaluation & Scoring** → Apply weighted criteria (relevance 40%, popularity 20%, etc.)
7. **Recommendation** → Present best-fit with alternatives and next steps

### Evaluation Criteria
| Criteria | Weight | Description |
|----------|--------|-------------|
| Relevance | 40% | How well it solves the user's problem |
| Popularity | 20% | Stars, forks, community adoption |
| Activity | 20% | Maintenance, recent commits, releases |
| Documentation | 10% | README quality, examples, API docs |
| Ease of Use | 10% | Installation complexity, learning curve |

### GitHub Integration
- Uses WebFetch to browse GitHub web pages (no API token required)
- Respects rate limits (60 requests/hour unauthenticated)
- Handles HTML parsing changes gracefully
- Implements exponential backoff for rate limiting

## Configuration

### No Settings Required
The plugin works out of the box with public GitHub access. No API tokens or configuration needed for basic functionality.

### Optional Enhancements (Future)
- GitHub API token for higher rate limits (5000 requests/hour)
- Language/framework preferences
- Minimum star thresholds
- Custom evaluation criteria weights

## Troubleshooting

### Common Issues

**Rate Limiting (403/429 Errors)**
- Cause: Too many requests to GitHub
- Solution: Wait before retrying, use fewer topics, implement exponential backoff

**Topic Not Found (404 Errors)**
- Cause: Topic doesn't exist or typo in topic name
- Solution: Try alternative topic names, use broader categories

**No Suitable Repositories Found**
- Cause: Niche requirement or too restrictive filters
- Solution: Broaden search criteria, lower star threshold, consider component-based solutions

**HTML Parsing Failures**
- Cause: GitHub changed page structure
- Solution: Update selector patterns, use alternative data sources

### Debug Mode
For development and troubleshooting:
```bash
# Check plugin structure
cc --plugin-dir ~/workspace/vibe-coding-kit --debug

# Test individual components
cc --plugin-dir ~/workspace/vibe-coding-kit --test-skill opensource-finder
```

## Development

### Project Structure
```
opensource-finder/
├── .claude-plugin/
│   └── plugin.json              # Plugin manifest
├── commands/
│   └── find-opensource.md       # Slash command
├── agents/
│   └── opensource-suggester.md  # Proactive agent
├── skills/
│   └── opensource-finder/       # Core skill
│       ├── SKILL.md             # Skill entry point
│       ├── references/          # Detailed documentation
│       ├── scripts/             # Example utilities
│       └── examples/            # Worked examples
└── README.md                    # This file
```

### Extending the Plugin

#### Adding New Domain Mappings
Edit `skills/opensource-finder/scripts/topic_generator.py`:
```python
DOMAIN_MAPPINGS = {
    'new-domain': ['topic-1', 'topic-2', 'topic-3'],
    # ... existing mappings
}
```

#### Adding New Evaluation Criteria
Edit `skills/opensource-finder/references/evaluation-criteria.md`:
- Add new criteria to the weighted scoring system
- Update evaluation process documentation
- Add examples of how to apply the criteria

#### Creating New Examples
Add files to `skills/opensource-finder/examples/`:
- Follow the existing example structure
- Include real repository data
- Show complete workflow from problem to recommendation

### Validation
```bash
# From plugin-dev directory
./scripts/validate-plugin.sh ~/workspace/vibe-coding-kit

# Validate skill structure
./skills/claude-skills/scripts/validate-skill.sh skills/opensource-finder
```

## Limitations

### Current Limitations
- **Rate Limits**: 60 requests/hour without GitHub token
- **Topic Coverage**: Limited to GitHub topics (not all repositories)
- **Language Bias**: English-centric topic names and descriptions
- **Platform**: GitHub only (not GitLab, Bitbucket, etc.)

### Future Enhancements
1. GitHub API integration for authenticated searches
2. Multi-platform search (GitLab, npm, PyPI, etc.)
3. Advanced filtering (license, dependencies, security)
4. Historical trend analysis (repository growth, issue resolution time)
5. Machine learning for better relevance scoring

## Contributing

### Areas for Contribution
1. **New Domain Mappings**: Add mappings for emerging technologies
2. **Additional Examples**: Create examples for different problem domains
3. **Evaluation Criteria**: Suggest improvements to scoring system
4. **Bug Fixes**: HTML parsing updates, rate limit handling improvements
5. **Documentation**: Clarify workflows, add troubleshooting guides

### Development Process
1. Fork the repository
2. Create feature branch
3. Make changes with tests/examples
4. Submit pull request with description

## License

MIT License - see LICENSE file for details.

## Acknowledgments

- GitHub for providing the topic and repository data
- Claude Code plugin system for enabling this integration
- Open-source community for creating the solutions this plugin helps discover

## Support

- **Issues**: Report bugs or feature requests via GitHub Issues
- **Questions**: Use GitHub Discussions for usage questions
- **Contributions**: Pull requests welcome for improvements

---

**Happy open-source discovering!** 🎉

*This plugin helps you spend less time searching and more time building with proven, community-maintained solutions.*