#!/bin/bash
# Example script for opensource-finder skill
# Demonstrates checking GitHub topic existence and extracting basic info

set -euo pipefail

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Check if curl is available
if ! command -v curl &> /dev/null; then
    echo -e "${RED}Error: curl is required but not installed${NC}"
    exit 1
fi

check_topic() {
    local topic="$1"
    local url="https://github.com/topics/${topic}"

    echo -e "${BLUE}Checking topic: ${topic}${NC}"
    echo -e "URL: ${url}"

    # Make HTTP request (follow redirects, silent, show only errors)
    if curl -s -L -f -I "${url}" > /dev/null 2>&1; then
        echo -e "${GREEN}✓ Topic exists${NC}"

        # Fetch page and extract repository count if possible
        local page_content
        page_content=$(curl -s -L "${url}" || echo "")

        if [[ -n "$page_content" ]]; then
            # Extract repository count (approximate)
            local repo_count
            repo_count=$(echo "$page_content" | grep -o 'data-testid="repository-card"' | wc -l || echo "0")
            echo -e "  Found ${repo_count} repositories on first page"

            # Extract topic description if available
            local description
            description=$(echo "$page_content" | grep -A2 'class="f4 mb-3"' | tail -1 | sed 's/^[[:space:]]*//;s/[[:space:]]*$//' || echo "")
            if [[ -n "$description" && "$description" != " " ]]; then
                echo -e "  Description: ${description}"
            fi
        fi

        return 0
    else
        echo -e "${RED}✗ Topic not found${NC}"
        return 1
    fi
}

generate_related_topics() {
    local base_topic="$1"

    echo -e "\n${YELLOW}Suggested related topics for '${base_topic}':${NC}"

    case "$base_topic" in
        web-scraping)
            echo "  • scraper"
            echo "  • data-extraction"
            echo "  • crawler"
            echo "  • automation"
            ;;
        react)
            echo "  • react-components"
            echo "  • ui-library"
            echo "  • frontend"
            echo "  • javascript-framework"
            ;;
        python)
            echo "  • python-library"
            echo "  • python-script"
            echo "  • python-package"
            ;;
        cli)
            echo "  • command-line"
            echo "  • terminal"
            echo "  • shell-tools"
            ;;
        *)
            echo "  • ${base_topic}-library"
            echo "  • ${base_topic}-tool"
            echo "  • ${base-topic}-package"
            ;;
    esac
}

main() {
    if [[ $# -eq 0 ]]; then
        echo "Usage: $0 <topic1> [topic2] [topic3] ..."
        echo "Example: $0 web-scraping python cli"
        exit 1
    fi

    echo -e "${BLUE}GitHub Topic Checker${NC}"
    echo "======================"

    local existing_topics=()
    local missing_topics=()

    for topic in "$@"; do
        if check_topic "$topic"; then
            existing_topics+=("$topic")
        else
            missing_topics+=("$topic")
        fi
        echo
    done

    # Summary
    echo -e "${BLUE}Summary:${NC}"
    echo -e "${GREEN}Found ${#existing_topics[@]} topics${NC}"
    if [[ ${#existing_topics[@]} -gt 0 ]]; then
        echo "  • ${existing_topics[*]}"
    fi

    echo -e "${RED}Missing ${#missing_topics[@]} topics${NC}"
    if [[ ${#missing_topics[@]} -gt 0 ]]; then
        for missing in "${missing_topics[@]}"; do
            echo "  • ${missing}"
            generate_related_topics "$missing"
        done
    fi

    # Recommendations
    echo -e "\n${YELLOW}Next steps:${NC}"
    if [[ ${#existing_topics[@]} -gt 0 ]]; then
        echo "1. Browse existing topics:"
        for topic in "${existing_topics[@]}"; do
            echo "   https://github.com/topics/${topic}"
        done
        echo "2. Sort repositories by stars (default)"
        echo "3. Filter by programming language if needed"
        echo "4. Check READMEs of top 5 repositories"
    else
        echo "1. Try the related topics suggested above"
        echo "2. Search GitHub: https://github.com/search?q=topic:[topic]"
        echo "3. Consider broader or alternative terms"
    fi
}

main "$@"