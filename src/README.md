## Source Code Directory

This directory contains the core modules of the SaaS Advisor application.

### Files

- **`__init__.py`**: Package initialization file
- **`data_collector.py`**: Handles RSS feed parsing and job board scraping
  - Fetches articles from Medium, HackerNews, and IndieHackers
  - Scrapes permitted job boards
  - Extracts SaaS tool mentions using regex patterns
  
- **`sentiment_analyzer.py`**: Performs sentiment analysis on articles
  - Uses TextBlob for sentiment scoring
  - Normalizes scores to 0-100 scale
  - Aggregates sentiment by tool name
  
- **`workflow.py`**: LangGraph workflow orchestration
  - Defines AgentState structure
  - Implements workflow nodes (input, gather_data, analyze, aggregate)
  - Runs the complete recommendation pipeline

### Architecture

```
User Query → input_node → gather_data_node → 
analyze_sentiment_node → aggregate_recommendations_node → Results
```

Data flows through the state object which accumulates information at each step.

