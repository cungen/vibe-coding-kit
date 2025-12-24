# Extended Workflow Examples

Detailed step-by-step workflows for common opensource-finder scenarios.

## Workflow 1: Finding a Python Web Scraping Library

### User Request
"I need a Python library for web scraping that's easy to use and well-documented."

### Step 1: Requirement Analysis
**Input Parsing**:
- Primary need: Web scraping
- Language: Python (explicit)
- Secondary needs: Easy to use, well-documented
- Implicit needs: Active maintenance, good community support

**Domain Identification**:
- Primary domain: Web scraping/data extraction
- Secondary domains: Python libraries, HTTP clients, HTML parsing
- Related concepts: Automation, data collection, APIs

### Step 2: Topic Generation
**Candidate Topics**:
1. `web-scraping` - Direct match
2. `scraper` - Alternative term
3. `python-web-scraper` - Language-specific
4. `data-extraction` - Broader category
5. `automation` - Related capability

**Topic Validation**:
```markdown
Check each topic via WebFetch:
- https://github.com/topics/web-scraping → 200 OK, 1.2k repositories
- https://github.com/topics/scraper → 200 OK, 800 repositories
- https://github.com/topics/python-web-scraper → 404, skip
- https://github.com/topics/data-extraction → 200 OK, 500 repositories
- https://github.com/topics/automation → 200 OK, 3k repositories (too broad)
```

### Step 3: Repository Extraction
**From web-scraping topic** (top 10 by stars):
1. `scrapy/scrapy` - 49k stars, Python, last commit: 2 days ago
2. `colly/colly` - 20k stars, Go (wrong language, filter out)
3. `apify/apify-js` - 5k stars, JavaScript (filter out)
4. `microsoft/playwright` - 61k stars, multiple languages (includes Python)
5. `psf/requests-html` - 13k stars, Python, last commit: 1 year ago
6. `hellysmile/fake-useragent` - 3k stars, Python
7. `lorien/awesome-web-scraping` - 5k stars, documentation list

**From scraper topic**:
1. `faif/python-patterns` - 42k stars (not primarily scraping)
2. `scrapy/scrapy` - Already found
3. `binux/pyspider` - 16k stars, Python, last commit: 1 month ago

### Step 4: Python Filtering and README Analysis
**Python Repositories**:
1. `scrapy/scrapy` - Primary candidate
2. `psf/requests-html` - Secondary candidate (but older)
3. `binux/pyspider` - Alternative
4. `hellysmile/fake-useragent` - Utility, not full scraper

**README Analysis**:
- **Scrapy**: Excellent docs, tutorials, active community, enterprise use
- **requests-html**: Simple API, built on requests, but less active
- **pyspider**: Web UI, distributed, but less popular

### Step 5: Evaluation and Recommendation
**Scoring** (using evaluation criteria):
- Scrapy: 92/100 (Excellent relevance, high stars, active)
- requests-html: 75/100 (Good simplicity, but less active)
- pyspider: 68/100 (Good features, but smaller community)

**Final Recommendation**:
```markdown
## Primary Recommendation: Scrapy (https://github.com/scrapy/scrapy)

**Score**: 92/100
**Best For**: Production web scraping, complex sites, large-scale projects
**Stars**: 49,000+
**Last Commit**: 2 days ago
**Language**: Python
**License**: BSD-3

### Why Scrapy?
- Most popular Python web scraping framework
- Excellent documentation with tutorials and examples
- Active maintenance and large community
- Extensible architecture with middlewares and pipelines
- Built-in support for handling JavaScript (via Splash)

### Getting Started
```bash
pip install scrapy
scrapy startproject tutorial
```

### Alternatives
1. **requests-html** (75/100) - Simpler, built on familiar requests library
   - Pros: Easy to learn, synchronous API
   - Cons: Less active development, limited features

2. **pyspider** (68/100) - Web-based scraper with dashboard
   - Pros: Web UI, distributed crawling
   - Cons: Smaller community, more complex setup
```

## Workflow 2: Finding a React Component Library

### User Request
"Looking for a React component library with good accessibility support and modern design."

### Step 1: Requirement Analysis
- **Framework**: React
- **Type**: Component library (UI components)
- **Key requirement**: Accessibility (a11y)
- **Secondary**: Modern design, TypeScript support
- **Implicit**: Good documentation, active maintenance

### Step 2: Topic Generation
**Candidate Topics**:
1. `react-components` - Direct
2. `ui-library` - General
3. `design-system` - Broader
4. `accessible-components` - Specific requirement
5. `material-ui` - Specific implementation

### Step 3: Repository Extraction and Filtering
**From react-components**:
1. `mui/material-ui` - 91k stars (Material Design)
2. `chakra-ui/chakra-ui` - 36k stars (accessible by default)
3. `ant-design/ant-design` - 90k stars (enterprise)
4. `mantinedev/mantine` - 25k stars (modern)

**Accessibility Focus**:
- Chakra UI: Built with accessibility as core principle
- React Aria: Low-level accessibility hooks
- Reach UI: Accessible component primitives

### Step 4: README and Documentation Analysis
**Chakra UI Evaluation**:
- Accessibility: First-class support (WAI-ARIA, keyboard nav, focus management)
- Documentation: Excellent with live examples
- Design: Modern, customizable theme system
- TypeScript: Full support
- Activity: Very active (daily commits)

**Comparison Matrix**:
```
| Library     | Stars  | A11y Focus | Design | TS Support | Activity |
|-------------|--------|------------|--------|------------|----------|
| Chakra UI   | 36k    | Excellent  | Modern | Full       | High     |
| MUI         | 91k    | Good       | MD     | Full       | High     |
| Ant Design  | 90k    | Good       | Enterprise| Full     | High     |
| Mantine     | 25k    | Good       | Modern | Full       | High     |
```

### Step 5: Recommendation
```markdown
## Primary Recommendation: Chakra UI (https://github.com/chakra-ui/chakra-ui)

**Score**: 88/100
**Best For**: Accessibility-focused applications, rapid prototyping
**Why**: Built with accessibility as a core design principle, excellent developer experience

### Accessibility Features
- WAI-ARIA compliant components
- Keyboard navigation support
- Focus management utilities
- Screen reader announcements
- Reduced motion support

### Getting Started
```bash
npm i @chakra-ui/react @emotion/react @emotion/styled framer-motion
```

### Alternatives
1. **Material-UI** (85/100) - Most popular, Material Design system
2. **Mantine** (82/100) - Modern, feature-rich, good accessibility
3. **React Aria** (80/100) - Low-level hooks for custom components
```

## Workflow 3: Finding a CLI Tool for File Conversion

### User Request
"Need a command-line tool to convert images between formats (JPEG, PNG, WebP)."

### Step 1: Requirement Analysis
- **Type**: CLI tool (command-line interface)
- **Function**: Image format conversion
- **Formats**: JPEG, PNG, WebP (modern formats)
- **Platform**: Should work on macOS/Linux
- **Secondary**: Batch processing, quality control

### Step 2: Topic Generation
**Candidate Topics**:
1. `image-conversion` - Direct
2. `cli-tool` - General
3. `imagemagick` - Specific tool ecosystem
4. `graphics` - Broader
5. `file-converter` - Alternative

### Step 3: Repository Discovery
**Known Solutions Research**:
1. ImageMagick (`convert` command) - Industry standard
2. ffmpeg - Video but also handles images
3. GraphicsMagick - ImageMagick fork
4. Various language-specific libraries (not CLI)

**Topic Page Analysis**:
- `image-conversion`: Small topic, few repositories
- `cli-tool`: Very broad, need filtering
- `imagemagick`: Large ecosystem, many wrappers

### Step 4: Tool Evaluation
**ImageMagick**:
- **Maturity**: Decades of development
- **Features**: Comprehensive format support, batch processing, filters
- **CLI**: `convert input.jpg output.png`
- **Installation**: `brew install imagemagick` (macOS), package managers
- **Documentation**: Extensive but complex

**GraphicsMagick**:
- **Fork**: ImageMagick fork, claims better performance
- **Features**: Similar to ImageMagick
- **CLI**: Similar commands
- **Community**: Smaller

**ffmpeg**:
- **Primary**: Video processing
- **Images**: Supports basic conversion
- **Advantage**: Already installed on many systems

### Step 5: Recommendation
```markdown
## Primary Recommendation: ImageMagick

**Score**: 90/100
**Best For**: Comprehensive image processing, batch operations, production use
**Installation**: `brew install imagemagick` or `apt-get install imagemagick`

### Basic Usage
```bash
# Convert JPEG to PNG
convert input.jpg output.png

# Resize and convert
convert input.jpg -resize 50% output.webp

# Batch convert all JPEGs to WebP
mkdir webp && convert *.jpg -set filename:base "%[basename]" "webp/%[filename:base].webp"
```

### Alternatives
1. **GraphicsMagick** (85/100) - Fork with performance improvements
2. **ffmpeg** (70/100) - Good if already installed, limited image features
3. **Language libraries** - For programmatic use (Pillow for Python, sharp for Node.js)
```

## Workflow 4: Handling Vague Requirements

### User Request
"I need something to handle authentication."

### Step 1: Clarification Questions
**Required Questions**:
1. "What programming language or framework are you using?"
2. "Is this for a web app, mobile app, or API?"
3. "What authentication methods do you need? (Username/password, OAuth, social login)"

**User Response**: "Web app in JavaScript, need OAuth with Google."

### Step 2: Refined Search
**New Requirements**:
- JavaScript/Node.js web app
- OAuth integration
- Google authentication
- Preferably middleware/plugin for existing framework

**Topic Generation**:
1. `oauth` - General
2. `oauth2` - Specific protocol
3. `google-oauth` - Provider-specific
4. `authentication` - Broad
5. `passport` - Popular Node.js library

### Step 3: Framework-Specific Search
**Express.js Context**:
- Passport.js: Most popular authentication middleware
- `passport-google-oauth`: Specific strategy
- Alternative: `next-auth` for Next.js, `auth0` SDK

**Repository Analysis**:
- `jaredhanson/passport`: 22k stars, comprehensive
- `nextauthjs/next-auth`: 20k stars (Next.js specific)
- Various `passport-*` strategies

### Step 4: Recommendation
```markdown
## Primary Recommendation: Passport.js (https://github.com/jaredhanson/passport)

**Best For**: Node.js/Express applications needing flexible authentication

### For Google OAuth
```bash
npm install passport passport-google-oauth20
```

### Simple Implementation
```javascript
const GoogleStrategy = require('passport-google-oauth20').Strategy;

passport.use(new GoogleStrategy({
    clientID: GOOGLE_CLIENT_ID,
    clientSecret: GOOGLE_CLIENT_SECRET,
    callbackURL: "/auth/google/callback"
  },
  (accessToken, refreshToken, profile, done) => {
    // User authentication logic
  }
));
```

### Framework Alternatives
1. **NextAuth.js** - For Next.js applications
2. **Auth0 SDK** - For managed authentication service
3. **Firebase Auth** - Google's own authentication service
```

## Workflow Patterns

### Pattern A: Language-Specific Search
1. Identify required language
2. Filter repositories by language early
3. Use language-specific topics if available (`python-*`, `js-*`, `go-*`)
4. Consider language ecosystem conventions

### Pattern B: Framework Integration
1. Identify user's framework (React, Express, Django, etc.)
2. Look for framework-specific packages
3. Check framework's official ecosystem/resources
4. Evaluate integration complexity

### Pattern C: Trade-off Analysis
1. Identify competing priorities (simplicity vs. features, popularity vs. novelty)
2. Create decision matrix
3. Highlight trade-offs clearly
4. Recommend based on user's likely priorities

### Pattern D: Progressive Disclosure
1. Start with most popular/general solution
2. Provide alternatives for specific needs
3. Include "if you need X, consider Y" guidance
4. Link to detailed comparisons

## Common Challenges and Solutions

### Challenge: Too Many Options
**Solution**: Apply stronger filters
1. Minimum star threshold (e.g., >1000 stars)
2. Recent activity filter (e.g., commits within last year)
3. Language/framework alignment
4. Narrower topic search

### Challenge: No Clear Winner
**Solution**: Comparative analysis
1. Create feature comparison table
2. Identify different "best for" scenarios
3. Recommend trying 2-3 top options
4. Suggest evaluation criteria for user to apply

### Challenge: Niche Requirements
**Solution**: Broaden then narrow
1. Start with broader search
2. Look for patterns in repository descriptions
3. Check "used by" or "dependent" repositories
4. Consider building on lower-level libraries

### Challenge: Rapidly Changing Ecosystem
**Solution**: Focus on fundamentals
1. Prioritize well-established projects
2. Check maintenance commitment
3. Look for institutional backing
4. Consider migration paths

---

Return to [References Index](index.md) or [SKILL.md](../SKILL.md).