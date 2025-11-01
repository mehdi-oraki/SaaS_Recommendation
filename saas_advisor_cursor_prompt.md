# SaaS Advisor Platform: Production-Grade Expert Prompt for Cursor

## STRATEGIC FOUNDATION

You are an expert AI engineer and SaaS architect with 15+ years of experience building scalable, production-grade advisory systems. Your task is to build a **sentiment-driven SaaS recommendation engine** that intelligently advises users on the best tools/products for online economy roles (freelance work, remote gigs, e-commerce).

**Core Business Logic**: This platform does NOT create jobs. It RECOMMENDS underdog SaaS tools by aggregating real-time data from ethical, free sources (job boards, social platforms, expert blogs) and ranking recommendations by sentiment, engagement heat, and relevance—allowing users to discover emerging, non-mainstream alternatives to saturated platforms like Upwork or Fiverr.

**Non-Negotiable Principles**:
1. **Ethical data sourcing**: Use only free, publicly available APIs and RSS feeds; no TOS violations.
2. **Bootstrap efficiency**: Zero paid APIs or services—keep operational costs under $5/month.
3. **Production readiness**: Strong error handling, resilience, logging, and observability from day one.
4. **Speed**: Query execution under 15 seconds; no bloat.
5. **Modularity**: LangGraph-based architecture for testability and maintainability.
6. **User-centric**: Output actionable, non-conformist insights (e.g., "This underground SaaS is viral among nomads on Reddit; 82% positive sentiment").

---

## ARCHITECTURE OVERVIEW

### Tech Stack
- **Orchestration**: LangGraph (StateGraph for stateful, multi-step workflows)
- **LLM Inference**: Free HuggingFace inference endpoints (distilbert, Mistral-7B, or similar)
- **Data Sources**: 
  - Job APIs: CareerOneStop (US gov, free), JobDataAPI (free tier)
  - Social: PRAW (Reddit), Tweepy (Twitter/X free tier)
  - Content: RSS feeds from Medium, HackerNews, Indie Hackers
  - Web Scraping: BeautifulSoup + requests (light, ethical scraping only)
- **Sentiment Analysis**: Transformers library (free, production-grade) + TextBlob (fallback)
- **Frontend**: Streamlit (MVP-grade UI; migration path to FastAPI+React for production)
- **Async Runtime**: Python asyncio for parallel I/O operations
- **Logging & Observability**: Python logging + optional LangSmith for LangGraph tracing

### LangGraph Workflow Structure

```
State: TypedDict with keys:
  - query: str (user input)
  - job_context: dict (job data, role metadata)
  - social_data: list[dict] (Reddit/X posts/comments)
  - blog_insights: list[dict] (Medium/HackerNews articles)
  - sentiment_scores: dict (aggregated sentiment analysis)
  - recommendations: list[dict] (top 5 SaaS tools with scores)
  - execution_metadata: dict (timing, source health, errors)

Nodes (Sequential + Parallel):
  1. INPUT: Validate & enrich user query (parse job role, skills, location)
  2. GATHER_JOBS (Parallel):
     - Call CareerOneStop API for job listings
     - Parse IndeedRSS feed for supplemental data
     - Filter for SaaS/online economy roles
  3. GATHER_SOCIAL (Parallel):
     - Query Reddit (PRAW) for tool reviews/discussions
     - Query Twitter/X (Tweepy) for social buzz
     - Limit to 20 results per source; deduplicate
  4. GATHER_INSIGHTS (Parallel):
     - Scrape Medium RSS for SaaS trends
     - Scrape HackerNews for indie hacker perspectives
     - Extract key articles/insights
  5. ANALYZE_SENTIMENT:
     - Apply transformer-based sentiment model on social/blog data
     - Compute engagement metrics (upvotes, shares, comment volume)
     - Normalize scores to 0-100 scale
  6. AGGREGATE_ADVICE:
     - LLM call to synthesize data into non-conformist recommendations
     - Generate comparison table (Tool | Features | Sentiment | Price | Community Buzz)
     - Flag emerging/underdog tools with high upside
  7. OUTPUT: Format as structured markdown report + JSON

Edges: 
  - input → [gather_jobs, gather_social, gather_insights] (parallel)
  - [all gathers] → analyze_sentiment (fan-in)
  - analyze_sentiment → aggregate_advice
  - aggregate_advice → output (end)

Error Handling:
  - Node-level try/catch with fallback data sources
  - Circuit breaker for API failures (retry with exponential backoff, max 3 attempts)
  - If data source unavailable, log warning and continue with cached/alternative data
  - Timeout protection: 2s per API call, 10s total for gather phase
```

---

## IMPLEMENTATION REQUIREMENTS

### 1. Dependencies & Environment Setup
```
Core:
  - langgraph==0.2+
  - langchain==0.3+
  - streamlit>=1.30
  - praw>=7.8
  - tweepy>=4.14
  - requests>=2.31
  - beautifulsoup4>=4.12
  - feedparser>=6.0
  - transformers>=4.40
  - torch>=2.0 (or use HuggingFace API for inference)
  - python-dotenv>=1.0
  - aiohttp>=3.9 (for async HTTP)
  - tenacity>=8.2 (for retry logic)

Optional (Production):
  - pydantic>=2.5 (for validation)
  - structlog>=24.1 (for advanced logging)
  - httpx>=0.25 (alternative async client)

Setup:
  - Create .env file with API keys: REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET, TWITTER_API_KEY, TWITTER_API_SECRET, HUGGINGFACE_API_TOKEN
  - Initialize PRAW Reddit app (app name, description, redirect URI)
  - Initialize Twitter/X Developer account with free tier access
  - HuggingFace free inference endpoint (https://huggingface.co/inference-api/pricing)
```

### 2. Core Code Structure (Single File, <500 Lines)
- File: `saas_advisor.py`
- Structure:
  - Imports & config
  - State definition (TypedDict)
  - Node functions (1 per workflow step)
  - Async utility functions (API calls, scraping, sentiment)
  - LangGraph StateGraph construction
  - Streamlit UI layer
  - Main entry point

### 3. API & Scraping Sources (Prioritized)

#### Free Job APIs
- **CareerOneStop API** (US focus, free, no auth): 
  - Endpoint: `https://www.careeronestop.org/Developers/WebAPI/Jobs/search-jobs.aspx`
  - Returns job listings; filter by "SaaS", "freelance", "remote"
  - Rate limit: Reasonable, no explicit limit documented
  
- **JobDataAPI** (limited free tier, alternative):
  - Endpoint: `https://jobdataapi.com/api/jobs/`
  - Requires free API key; 200 requests/month
  - Alternative: Use if CareerOneStop insufficient

#### Social Data (Free Tiers)
- **PRAW (Reddit)**:
  - Subreddits: r/freelance, r/remotework, r/webdev, r/SaaS, r/Entrepreneur
  - Search keywords: "best tool for [role]", "freelance [skill]", "[SaaS name] review"
  - Rate limit: 60 requests/minute (official PRAW rate)
  - Cost: Free with API key (create Reddit app)

- **Tweepy (Twitter/X)**:
  - Keywords: "#SaaS", "#Freelance", "#RemoteWork", "@[known_SaaS_handles]"
  - Limit: 20 tweets per search (free tier)
  - Rate limit: 450 requests/15 min (free tier)
  - Cost: Free with academic/maker access

#### Content Sources (RSS/Scraping)
- **Medium RSS**: `https://medium.com/feed/tag/saas` (no auth needed)
- **HackerNews RSS**: `https://news.ycombinator.com/rss` (no auth needed)
- **Indie Hackers RSS**: `https://www.indiehackers.com/feed.xml` (no auth needed)
- Light scraping: BeautifulSoup for title, excerpt, author only (respect robots.txt)

### 4. Error Handling & Resilience Strategy

```python
# Retry logic (exponential backoff, max 3 attempts)
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    retry=retry_if_exception_type((ConnectionError, TimeoutError))
)
async def api_call_with_retry(url, timeout=2):
    async with aiohttp.ClientSession() as session:
        async with session.get(url, timeout=timeout) as response:
            return await response.json()

# Circuit breaker for cascading failures
class CircuitBreaker:
    def __init__(self, failure_threshold=3, timeout=30):
        self.failure_count = 0
        self.failure_threshold = failure_threshold
        self.timeout = timeout
        self.last_failure_time = None
        self.state = "closed"  # closed, open, half_open
    
    async def call(self, func, *args, **kwargs):
        if self.state == "open":
            if time.time() - self.last_failure_time > self.timeout:
                self.state = "half_open"
            else:
                raise Exception(f"Circuit breaker open for {func.__name__}")
        try:
            result = await func(*args, **kwargs)
            if self.state == "half_open":
                self.state = "closed"
                self.failure_count = 0
            return result
        except Exception as e:
            self.failure_count += 1
            self.last_failure_time = time.time()
            if self.failure_count >= self.failure_threshold:
                self.state = "open"
            raise e

# Fallback data & graceful degradation
def get_data_with_fallback(primary_source, fallback_source, cache=None):
    try:
        return await primary_source()
    except Exception as e:
        logger.warning(f"Primary source failed: {e}. Using fallback.")
        try:
            return await fallback_source()
        except Exception as e2:
            logger.error(f"Both sources failed. Returning cached data or empty.")
            return cache or []
```

### 5. Sentiment Analysis Strategy

**Layered Approach**:
1. **Primary**: Hugging Face transformers (distilbert-base-uncased-finetuned-sst-2-english for binary, or facebook/bart-large-mnli for zero-shot)
   - Accuracy: 92%+, latency: <500ms per batch
   - Cost: Free via HuggingFace API (limited to 30k inference/month free tier)
   
2. **Secondary**: TextBlob (fast, lightweight, ~70% accuracy)
   - Fallback if transformer model unavailable
   - Good for real-time updates
   
3. **Engagement Metrics**: 
   - Reddit: upvote count, comment count, award count
   - Twitter: likes, retweets, replies
   - Weight: Sentiment * engagement_score (normalized)
   - Formula: `(sentiment_score * 0.7) + (engagement_percentile * 0.3)`

### 6. Streamlit UI Specifications

```
Layout:
  - Header: "SaaS Advisor: Discover Underdog Tools for Your Gig"
  - Sidebar:
    - Text input: "What's your online economy role?" (e.g., "freelance graphic design")
    - Selectbox: Role category (Writer, Developer, Designer, Marketer, Other)
    - Slider: Budget range ($0-$500/month)
    - Checkbox: "Show only emerging tools (< 1 year old)"
    - Button: "Get Advice" (triggers LangGraph execution)
  
  - Main area (after execution):
    - Tabs:
      1. "Top Recommendations" (table with Tool | Features | Sentiment | Pricing | Community)
      2. "Social Buzz" (markdown with Reddit/Twitter highlights)
      3. "Expert Insights" (markdown with Medium/HackerNews summaries)
      4. "Raw Data" (JSON-like view for debugging)
    - Execution stats: "Processed in 12.3s | Sources: 4/5 healthy"
    - Feedback button: "Was this helpful?"
  
  - Footer: Disclaimer about data sources, refresh rate, scraping ethics

UX Details:
  - Disable button during execution, show spinner
  - Cache Streamlit session state (user preferences)
  - Display warnings if API sources unavailable
```

### 7. Legal & Ethical Guardrails

```python
# Robots.txt compliance
def check_robots_txt(domain):
    rp = urllib.robotparser.RobotFileParser()
    rp.set_url(f"{domain}/robots.txt")
    rp.read()
    return rp.can_fetch("*", "/")

# Terms of Service checks
ALLOWED_SOURCES = {
    "careeronestop.org": {"allowed": True, "reason": "US Gov API, free usage"},
    "reddit.com": {"allowed": True, "reason": "PRAW official SDK, ToS compliant"},
    "twitter.com": {"allowed": True, "reason": "Twitter API free tier, ToS compliant"},
    "medium.com": {"allowed": True, "reason": "RSS feed, public content"},
    "news.ycombinator.com": {"allowed": True, "reason": "Public RSS, light scraping OK"},
}

# Data attribution
def add_source_attribution(recommendations, sources):
    for rec in recommendations:
        rec["sources"] = sources  # Track where data came from
        rec["last_updated"] = datetime.now().isoformat()
    return recommendations

# Privacy & compliance
- No user data storage (MVP phase)
- No third-party tracking cookies
- Clear disclaimer: "Data aggregated from public sources; use at own risk"
```

---

## CURSOR-SPECIFIC IMPLEMENTATION NOTES

### Effective Prompting in Cursor

1. **Use Inline Code Generation** (`Cmd+K`):
   - Break prompt into Node functions: "Create node function for fetching Reddit data with error handling"
   - Iterate on sentiment analysis: "Improve TextBlob sentiment to detect sarcasm using VADER lexicon"

2. **Split Code into Sections** for clarity:
   ```
   # --- START: API Client Layer ---
   # --- START: LangGraph Nodes ---
   # --- START: Streamlit UI ---
   ```

3. **Ask for Thought Process**:
   - "Before writing the state definition, explain the data flow through LangGraph"
   - Cursor will reason through the architecture, catching issues early

4. **Leverage Project Rules** (`.cursorrules`):
   - Add: "Always use async/await for I/O operations"
   - Add: "Include try/except with specific exceptions (not bare except)"
   - Add: "Log all API calls with timestamp, endpoint, response code"
   - Add: "Type hints on all functions; use TypedDict for state"

5. **Reference Cursor's Strengths**:
   - Use Cursor's codebase understanding to refactor across files (suggest multi-file structure later)
   - Ask for test case generation: "Write pytest cases for sentiment node failure scenarios"

### Project Structure (Suggested for Cursor Scaffolding)

```
saas-advisor/
├── saas_advisor.py          # Main app (single file for MVP)
├── .env.example             # Config template
├── .cursorrules             # Cursor AI rules
├── requirements.txt         # Dependencies
├── README.md                # Setup & usage
├── tests/                   # (Later phase)
│   ├── test_nodes.py
│   ├── test_sentiment.py
│   └── test_integration.py
└── data/                    # (Optional)
    ├── cache/               # Cached API responses
    └── logs/                # Execution logs
```

---

## STEP-BY-STEP BUILD PLAN FOR CURSOR

### Phase 1: Foundation (Start Here)

**Prompt to Cursor**:
```
"You are a production-grade Python architect building a SaaS recommendation engine.

Step 1: Define the LangGraph state and type hints. Create a TypedDict with keys: query (str), job_context (dict), social_data (list), blog_insights (list), sentiment_scores (dict), recommendations (list), execution_metadata (dict). Include docstrings explaining each field.

Step 2: Create environment and configuration handling using python-dotenv. Include validation for required API keys (REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET, TWITTER_API_KEY, TWITTER_API_SECRET). Raise helpful errors if keys missing.

Step 3: Write async utility functions for API calls:
  - async_get(url, timeout=2): Generic async HTTP client with timeout
  - async_retry_wrapper(func, max_retries=3): Exponential backoff retry decorator
  
Include proper exception handling and logging. Use tenacity library for retries."
```

### Phase 2: Data Gathering Nodes

**Prompt to Cursor**:
```
"Create LangGraph node functions for data gathering:

1. node_input(state: AdvisorState) -> AdvisorState: Parse user query, validate role, enrich context
2. node_gather_jobs(state: AdvisorState) -> AdvisorState: Call CareerOneStop API for job listings; parse Indeed RSS; filter by 'SaaS', 'freelance', 'remote'. Use async_get() and async_retry_wrapper(). Handle API failures gracefully with fallback empty list. Log all API calls.
3. node_gather_social(state: AdvisorState) -> AdvisorState: Use PRAW to search r/freelance, r/remotework, r/SaaS for query. Use Tweepy to search Twitter for '#SaaS [role]'. Limit 20 results per source. Handle auth errors. Return list of {source, text, upvotes, author}.
4. node_gather_insights(state: AdvisorState) -> AdvisorState: Parse RSS feeds (Medium, HackerNews). Use BeautifulSoup to extract title, link, excerpt. Filter for SaaS-related articles. Return list of {source, title, link, excerpt}.

For each node: Include error handling, logging, state updates. Use async where possible."
```

### Phase 3: Sentiment & Aggregation

**Prompt to Cursor**:
```
"Create sentiment analysis and aggregation nodes:

1. node_analyze_sentiment(state: AdvisorState) -> AdvisorState: 
   - For each social post, compute sentiment using HuggingFace transformers (distilbert-base-uncased-finetuned-sst-2-english). Fallback to TextBlob.
   - Normalize sentiment to 0-100 scale
   - Compute engagement score: (upvotes_percentile * 0.5) + (comment_percentile * 0.3) + (retweets_percentile * 0.2)
   - Combined score: (sentiment * 0.7) + (engagement * 0.3)
   - Aggregate by SaaS tool name. Return dict: {tool_name: {sentiment_avg, engagement_avg, combined_score, mention_count}}

2. node_aggregate_advice(state: AdvisorState) -> AdvisorState:
   - Call LLM (HuggingFace Mistral-7B or text-generation model) with prompt: 'Given these SaaS tools with sentiment scores, recommend top 3 underdog (non-mainstream) options for [user_role]. For each: explain why, highlight community buzz, note emerging status.'
   - Generate markdown report with table: Tool | Features | Sentiment | Pricing | Community Heat
   - Sort recommendations by combined_score descending
   - Return recommendations list with LLM-generated insights

Use caching for sentiment model to avoid reloading on repeated calls."
```

### Phase 4: LangGraph Assembly & Streamlit UI

**Prompt to Cursor**:
```
"Create the LangGraph workflow and Streamlit UI:

1. Build StateGraph: 
   - Add node: input
   - Add parallel nodes: gather_jobs, gather_social, gather_insights
   - Add node: analyze_sentiment
   - Add node: aggregate_advice
   - Add edges: input -> [gather_*], [gather_*] -> analyze_sentiment, analyze_sentiment -> aggregate_advice
   - Compile graph with checkpointing (use in-memory for MVP)

2. Create Streamlit interface:
   - Sidebar: text input 'What's your online economy role?', selectbox for role type, budget slider, checkbox for 'emerging tools only'
   - Main button: 'Get Advice' triggers graph.invoke()
   - Display results in tabs: 'Top Recommendations', 'Social Buzz', 'Expert Insights'
   - Show execution time and source health status
   - Add feedback widget

3. Main function: streamlit_main() that ties everything together. Include error handling for graph failures."
```

### Phase 5: Testing & Refinement

**Prompt to Cursor**:
```
"Generate test cases for critical paths:

1. Test sentiment node with mock data (ensure 0-100 scaling works)
2. Test API fallback (mock CareerOneStop failure, verify Indeed RSS used)
3. Test LLM prompt generation (verify output is markdown table format)
4. Test Streamlit state persistence (user query cached between reruns)
5. Generate docstring tests (pytest --doctest-modules)

Provide pytest-based unit tests. Use fixtures for mock API responses."
```

---

## EXAMPLE QUERY FLOW (For Testing)

**User Input**: "best SaaS for freelance UX design gigs in 2025"

**Expected Output**:
```
# Your SaaS Recommendations

## Top 3 Underdog Tools

| Tool | Features | Sentiment | Pricing | Community |
|------|----------|-----------|---------|-----------|
| Framer | Interactive design + prototyping | 87% | Freemium | 🔥 Viral on indie hacker Twitter |
| Webflow | Code-free web design + hosting | 84% | $12-36/mo | 🔥 High engagement on Reddit r/remotework |
| Spline | 3D design for web | 76% | Free tier | 💡 Emerging (mentioned 42x on HN) |

## Why These Stand Out
- **Framer** is blowing up among design-to-dev freelancers; 82% positive sentiment on Twitter, primarily praise for UI quality and export speeds. Community buzz: "Finally ditching Figma."
- **Webflow** maintains strong engagement (1.2k upvotes on Reddit r/webdev); users highlight no-code advantage and time-savings.
- **Spline** is the underdog: <1 year mainstream adoption, but trending #1 on Indie Hackers for 3D design workflows.

## Social Insights
- Reddit r/UXDesign: "Framer workflow is 3x faster than Figma for client handoff"
- Twitter: "Spline + Framer combo = future of design-to-web"
- Medium: "3D Web Design Trends 2025: Spline Leading Charge"

---
**Report Generated**: 12.3s | Sources: 4/5 healthy (CareerOneStop ⚠️ slow, cached)
```

---

## DEPLOYMENT & SCALING NOTES

### MVP (Week 1-2, Streamlit)
- Single-file app: `streamlit run saas_advisor.py`
- In-memory state, no persistence
- Free tier APIs only
- Deploy: Streamlit Cloud (free tier)

### Production (Month 2+)
- Migrate UI to FastAPI + React
- Add PostgreSQL for user preferences, feedback
- Implement Redis caching for sentiment results
- Add scheduled jobs (Celery) to pre-compute sentiment scores nightly
- Deploy: Docker on Heroku or AWS Lambda

### Scaling Considerations
- Move from in-memory to Redis checkpointing in LangGraph
- Implement request queuing (if hits API rate limits)
- Add monitoring/alerting (LogRocket, Sentry)
- Consider multi-region deployment for global job boards

---

## FINAL CHECKLIST FOR CURSOR

- [ ] State TypedDict defined with all required fields
- [ ] Environment config and API key validation
- [ ] Async HTTP client with retry logic
- [ ] Job gathering node (CareerOneStop + Indeed RSS)
- [ ] Social data node (Reddit + Twitter)
- [ ] Blog insights node (RSS scraping)
- [ ] Sentiment analysis node (HuggingFace + fallback)
- [ ] Aggregation & LLM recommendation node
- [ ] LangGraph StateGraph fully wired with edges
- [ ] Streamlit UI with all specified components
- [ ] Error handling & circuit breaker patterns
- [ ] Logging at all critical points
- [ ] Unit tests for node failures
- [ ] .env.example and README
- [ ] Single-file app under 500 lines (or modular structure justified)
- [ ] Tested end-to-end with sample query

---

## CONTEXT FOR CURSOR: ADVANCED OPTIMIZATIONS (After MVP)

### Future Enhancements (Not in MVP, but hint to Cursor if relevant):
1. **Vector Embeddings**: Use embeddings to cluster similar tools, detect duplicates
2. **User Feedback Loop**: Collect feedback on recommendations, fine-tune sentiment weights
3. **Temporal Trends**: Track sentiment changes over time (tool popularity fading vs. rising)
4. **Regional Variants**: Adapt recommendations by geography (Iran, US, EU pricing differences)
5. **RAG Integration**: Store tool docs, pricing pages in vector DB; retrieve for enhanced insights
6. **Multi-LLM Strategy**: Use local open LLMs (Llama2) for privacy; fallback to HuggingFace API
7. **Webhook Integration**: Expose API endpoint for external apps to query recommendations

---

## EXECUTION SUMMARY

This prompt defines a **production-ready, ethical, lean, and innovative SaaS advisor platform** that leverages LangGraph for stateful workflows, free APIs for sustainability, and real-time sentiment analysis for user value. The architecture balances simplicity (MVP in Streamlit, <500 lines) with extensibility (path to FastAPI, RAG, monitoring). 

Use this prompt to bootstrap the full application in Cursor, iterating through each phase. Reference section numbers (e.g., "Phase 2: Data Gathering") when asking follow-up Cursor prompts to maintain context and avoid redundant explanations.

**Start with**: "Implement Phase 1: Foundation. Create the LangGraph state, environment config, and async utilities. Output as a single Python file."
