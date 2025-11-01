<div align="center">

# SaaS Advisor

**Free SaaS Tool Recommendations for Online Gig Workers**

Aggregates insights from Medium, HackerNews, and IndieHackers to recommend the best SaaS tools for your freelance or remote work.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-red.svg)](https://streamlit.io/)

</div>

---

## Table of Contents

- [Features](#features)
- [1. Quick Start](#1-quick-start)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
- [2. How It Works](#2-how-it-works)
  - [Data Collection](#data-collection)
  - [Sentiment Analysis](#sentiment-analysis)
  - [LangGraph Workflow](#langgraph-workflow)
  - [Recommendations Engine](#recommendations-engine)
- [3. Usage](#3-usage)
  - [Basic Search](#basic-search)
  - [Advanced Options](#advanced-options)
  - [Output Tabs](#output-tabs)
- [4. Project Structure](#4-project-structure)
- [5. Technical Details](#5-technical-details)
  - [Dependencies](#dependencies)
  - [Architecture](#architecture)
  - [Performance](#performance)
- [6. Limitations & Future Improvements](#6-limitations--future-improvements)
  - [Current Limitations](#current-limitations)
  - [Planned Enhancements](#planned-enhancements)
- [7. Contributing](#7-contributing)
- [8. License](#8-license)
- [9. Support](#9-support)
- [10. Acknowledgments](#10-acknowledgments)

---

## Features

- **Free & Open Source**: No API keys required, completely free to use
- **Real-time Data**: Aggregates latest articles from Medium, HackerNews, and IndieHackers
- **Sentiment Analysis**: Uses TextBlob to analyze tool mentions and community sentiment
- **Smart Recommendations**: LangGraph-powered workflow ranks tools by popularity and sentiment
- **Beautiful UI**: Clean Streamlit interface with insights panels and data tables
- **Fast & Lightweight**: Optimized for speed with async data fetching

---

## 1. Quick Start

### Prerequisites

- Python 3.9 or higher
- pip package manager

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/saas-agent.git
cd saas-agent
```

2. **Create a virtual environment** (recommended)
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On Linux/Mac
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt

# Download TextBlob corpora
python -m textblob.download_corpora
```

4. **Run the application**
```bash
streamlit run app.py
```

5. **Open your browser**
```
http://localhost:8501
```

---

## 2. How It Works

### Data Collection
The app collects data from free public sources:
- **Medium RSS**: Latest SaaS articles and trends
- **HackerNews RSS**: Developer perspectives and tool discussions
- **IndieHackers RSS**: Indie maker insights and tool reviews
- **RemoteOK**: Job board data for context

### Sentiment Analysis
- Uses TextBlob to analyze text sentiment
- Scores tools from 0-100 based on community sentiment
- Tracks mention frequency to identify trending tools

### LangGraph Workflow
```
User Query → Fetch RSS Feeds → Extract Tool Mentions → 
Analyze Sentiment → Rank Recommendations → Display Results
```

### Recommendations Engine
- Sorts tools by sentiment score × mention count
- Filters for relevance to user's query
- Displays top 10 recommendations with article links

---

## 3. Usage

### Basic Search
1. Enter your role or keywords (e.g., "freelance graphic design tools")
2. Click "Get Recommendations"
3. Browse top recommendations in the table
4. Click article links to read more

### Advanced Options
- **Role Category**: Filter by Writer, Developer, Designer, Marketer, or Other
- **Budget Slider**: Set your monthly budget range
- **Emerging Tools**: Check to show only trending tools
- **Demo Mode**: Use sample data for offline testing (great for development!)

### Output Tabs
- **Recommendations**: Ranked list of SaaS tools with sentiment scores
- **Insights**: Latest articles sorted by positivity
- **Raw Data**: Complete JSON output for debugging

---

## 4. Project Structure

```
saas-agent/
├── app.py                      # Streamlit UI entry point
├── requirements.txt            # Python dependencies
├── setup_corpora.py           # TextBlob corpora downloader
├── quickstart.py               # Quick start helper
├── install.sh / install.bat   # Installation scripts
├── LICENSE                     # MIT License
├── .gitignore                  # Git ignore rules
├── README.md                   # This file
├── CONTRIBUTING.md             # Contribution guidelines
└── src/
    ├── __init__.py             # Package init
    ├── README.md               # Source code documentation
    ├── data_collector.py       # RSS feeds & job boards
    ├── sentiment_analyzer.py   # TextBlob sentiment analysis
    ├── workflow.py             # LangGraph workflow
    └── demo_data.py            # Demo data for offline testing
```

---

## 5. Technical Details

### Dependencies
- **LangGraph**: Workflow orchestration and state management
- **Streamlit**: User interface
- **feedparser**: RSS feed parsing
- **BeautifulSoup4**: HTML parsing
- **TextBlob**: Sentiment analysis
- **aiohttp**: Async HTTP requests
- **python-dotenv**: Environment configuration

### Architecture
- **Modular Design**: Separate modules for data, analysis, and workflow
- **Async I/O**: Parallel data fetching for speed
- **Error Handling**: Graceful degradation when sources fail
- **Logging**: Comprehensive logging for debugging

### Performance
- Typical execution time: 5-15 seconds
- Concurrent RSS feed fetching
- In-memory caching for sentiment analysis

---

## 6. Limitations & Future Improvements

### Current Limitations
- Free RSS sources only (no paid APIs)
- Simple regex-based tool extraction
- No historical trend tracking
- No user preference storage

### Planned Enhancements
- [ ] Add more job board sources
- [ ] Implement vector embeddings for better extraction
- [ ] Add pricing information from official sources
- [ ] Cache results for faster repeat queries
- [ ] Add user feedback system

---

## 7. Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 8. License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 9. Support

- **Issues**: Report bugs on [GitHub Issues](https://github.com/yourusername/saas-agent/issues)
- **Questions**: Open a discussion on GitHub
- **Email**: your.email@example.com

---

## 10. Acknowledgments

- Built with [LangGraph](https://github.com/langchain-ai/langgraph)
- UI powered by [Streamlit](https://streamlit.io/)
- Sentiment analysis by [TextBlob](https://textblob.readthedocs.io/)
- Data sources: Medium, HackerNews, IndieHackers, RemoteOK

---

<div align="center">

Made with ❤️ for freelancers and remote workers

**Star this repo if you find it useful!** ⭐

</div>

