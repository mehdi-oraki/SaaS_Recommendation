# Changelog

All notable changes to the SaaS Advisor project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-01-11

### Added
- Initial release of SaaS Advisor
- LangGraph-powered workflow for recommendation engine
- RSS feed aggregation from Medium, HackerNews, and IndieHackers
- Job board scraping from permitted sources (RemoteOK)
- Sentiment analysis using TextBlob
- Beautiful Streamlit UI with:
  - Recommendations table
  - Insights panel with article links
  - Raw data view
  - Execution metrics
- Demo mode for offline testing
- Comprehensive documentation (README, CONTRIBUTING, source docs)
- Installation scripts for Windows and Linux
- Quick start helper script
- Setup scripts for TextBlob corpora
- MIT License

### Features
- Free and open source (no API keys required)
- Async data fetching for performance
- Graceful error handling and degradation
- Modular, maintainable codebase
- Offline demo mode for development
- Comprehensive logging

### Technical Stack
- Python 3.9+
- LangGraph for workflow orchestration
- Streamlit for UI
- TextBlob for sentiment analysis
- feedparser for RSS feeds
- BeautifulSoup for web scraping
- aiohttp for async HTTP requests

[1.0.0]: https://github.com/yourusername/saas-agent/releases/tag/v1.0.0

