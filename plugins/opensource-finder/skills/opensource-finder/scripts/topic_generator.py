#!/usr/bin/env python3
"""
Example script for opensource-finder skill.

Demonstrates how to generate GitHub topic keywords from a problem description.
This is a simplified example for educational purposes.

Usage:
    python3 topic_generator.py "I need a Python library for web scraping"

Output:
    Suggested topics: web-scraping, scraper, python-web, data-extraction
"""

import re
import sys
from typing import List

class TopicGenerator:
    """Generate GitHub topic suggestions from problem descriptions."""

    # Common domain to topic mappings
    DOMAIN_MAPPINGS = {
        # Programming languages
        'python': ['python', 'python-library', 'python-script'],
        'javascript': ['javascript', 'js', 'nodejs'],
        'java': ['java', 'java-library'],
        'go': ['golang', 'go'],
        'rust': ['rust', 'rust-lang'],

        # Problem domains
        'web scraping': ['web-scraping', 'scraper', 'data-extraction'],
        'api': ['api', 'rest-api', 'graphql'],
        'database': ['database', 'orm', 'sql', 'nosql'],
        'authentication': ['authentication', 'auth', 'oauth', 'jwt'],
        'ui': ['ui', 'user-interface', 'gui'],
        'cli': ['cli', 'command-line', 'terminal'],
        'testing': ['testing', 'unit-testing', 'test-framework'],
        'machine learning': ['machine-learning', 'ml', 'ai'],
        'data visualization': ['data-visualization', 'charts', 'graphs'],

        # Frameworks
        'react': ['react', 'reactjs', 'react-components'],
        'vue': ['vue', 'vuejs'],
        'angular': ['angular'],
        'express': ['express', 'expressjs', 'nodejs'],
        'django': ['django', 'python-web'],
        'flask': ['flask', 'python-web'],
    }

    # Common word variations and synonyms
    SYNONYMS = {
        'library': ['library', 'package', 'module', 'tool'],
        'framework': ['framework', 'library', 'platform'],
        'tool': ['tool', 'utility', 'application', 'program'],
        'scraping': ['scraping', 'scraper', 'crawler', 'extraction'],
        'conversion': ['conversion', 'converter', 'transform'],
        'processing': ['processing', 'processor', 'handler'],
    }

    @classmethod
    def generate_topics(cls, problem_description: str) -> List[str]:
        """
        Generate GitHub topic suggestions from a problem description.

        Args:
            problem_description: User's problem description

        Returns:
            List of suggested GitHub topic names
        """
        description = problem_description.lower()
        topics = set()

        # Step 1: Direct keyword extraction
        words = re.findall(r'\b[a-z][a-z-]*\b', description)
        for word in words:
            if len(word) > 3:  # Skip short words
                # Add as kebab-case topic
                topic = word.replace('_', '-').replace(' ', '-')
                topics.add(topic)

        # Step 2: Domain-based topic generation
        for domain, domain_topics in cls.DOMAIN_MAPPINGS.items():
            if domain in description:
                for topic in domain_topics:
                    topics.add(topic)

        # Step 3: Synonym expansion
        for base_word, synonyms in cls.SYNONYMS.items():
            if base_word in description:
                for synonym in synonyms:
                    topics.add(synonym)

        # Step 4: Generate compound topics
        # Combine language + domain when both present
        language_keywords = ['python', 'javascript', 'java', 'go', 'rust', 'c++', 'c#']
        for lang in language_keywords:
            if lang in description:
                # Look for domains in description
                for domain in cls.DOMAIN_MAPPINGS.keys():
                    if domain in description and domain not in language_keywords:
                        # Create language-domain compound
                        compound = f"{lang}-{domain.replace(' ', '-')}"
                        topics.add(compound)

        # Step 5: Filter and sort
        # Remove overly generic topics
        generic_topics = {'library', 'tool', 'framework', 'application', 'software'}
        topics = topics - generic_topics

        # Convert to list and sort
        result = list(topics)
        result.sort()

        return result[:10]  # Return top 10 topics

    @classmethod
    def format_topic_urls(cls, topics: List[str]) -> List[str]:
        """Format topics as GitHub topic URLs."""
        urls = []
        for topic in topics:
            # GitHub topics are kebab-case, lowercase
            formatted_topic = topic.lower().replace(' ', '-').replace('_', '-')
            url = f"https://github.com/topics/{formatted_topic}"
            urls.append(url)
        return urls

def main():
    """Command-line interface."""
    if len(sys.argv) < 2:
        print("Usage: python3 topic_generator.py \"problem description\"")
        sys.exit(1)

    problem = ' '.join(sys.argv[1:])
    generator = TopicGenerator()

    print(f"Problem: {problem}")
    print("\nAnalyzing requirements...")

    topics = generator.generate_topics(problem)
    urls = generator.format_topic_urls(topics)

    print(f"\nSuggested GitHub topics ({len(topics)}):")
    for i, (topic, url) in enumerate(zip(topics, urls), 1):
        print(f"{i:2}. {topic:30} -> {url}")

    print("\nRecommended search strategy:")
    print("1. Check each topic URL to see if it exists")
    print("2. Browse repositories on active topic pages")
    print("3. Filter by stars, language, and recent activity")
    print("4. Read READMEs of top candidates")

    return topics

if __name__ == "__main__":
    main()