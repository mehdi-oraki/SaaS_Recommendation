"""LangGraph workflow for SaaS recommendations."""
from typing import TypedDict, List, Dict, Optional
from langgraph.graph import StateGraph, END
import asyncio
import logging
import nest_asyncio
from src.data_collector import fetch_all_feeds, scrape_job_boards, extract_saas_mentions
from src.sentiment_analyzer import analyze_article_sentiment, aggregate_tool_sentiment
nest_asyncio.apply()

logger = logging.getLogger(__name__)


class AgentState(TypedDict):
    """State structure for the workflow."""
    query: str
    articles: List[Dict]
    jobs: List[Dict]
    saas_mentions: List[str]
    sentiment_scores: Dict[str, Dict]
    recommendations: List[Dict]
    execution_time: float

def input_node(state: AgentState) -> AgentState:
    """Process user input."""
    logger.info(f"Processing query: {state['query']}")
    return state


def gather_data_node(state: AgentState) -> AgentState:
    """Gather data from RSS feeds and job boards."""
    query = state.get("query", "")
    
    # Fetch data in parallel using asyncio (Streamlit-safe)
    try:
        loop = asyncio.get_event_loop()
    except RuntimeError:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
    
    articles, jobs = loop.run_until_complete(asyncio.gather(
        fetch_all_feeds(query),
        scrape_job_boards(query)
    ))
    
    # Analyze sentiment
    analyzed_articles = analyze_article_sentiment(articles)
    
    # Extract SaaS mentions
    all_text = " ".join([
        f"{a.get('title', '')} {a.get('summary', '')}" 
        for a in analyzed_articles
    ])
    saas_mentions = extract_saas_mentions(all_text)
    
    state["articles"] = analyzed_articles
    state["jobs"] = jobs
    state["saas_mentions"] = saas_mentions
    
    logger.info(f"Gathered {len(articles)} articles, {len(jobs)} jobs, {len(saas_mentions)} SaaS mentions")
    
    return state

def analyze_sentiment_node(state: AgentState) -> AgentState:
    """Analyze sentiment for mentioned SaaS tools."""
    if not state["saas_mentions"]:
        state["sentiment_scores"] = {}
        return state
    
    # Aggregate sentiment
    scores = aggregate_tool_sentiment(state["articles"], state["saas_mentions"])
    state["sentiment_scores"] = scores
    
    logger.info(f"Analyzed sentiment for {len(scores)} tools")
    
    return state


def aggregate_recommendations_node(state: AgentState) -> AgentState:
    """Generate final recommendations."""
    scores = state.get("sentiment_scores", {})
    articles = state.get("articles", [])
    
    # Sort by sentiment and mention count
    sorted_tools = sorted(
        scores.items(), 
        key=lambda x: x[1]["avg_sentiment"] * x[1]["mention_count"],
        reverse=True
    )
    
    # Generate recommendations
    recommendations = []
    for tool, metrics in sorted_tools[:10]:  # Top 10
        # Find most relevant article
        relevant_article = None
        for article in articles:
            if tool.lower() in article.get("title", "").lower():
                relevant_article = article
                break
        
        recommendations.append({
            "tool": tool,
            "sentiment_score": metrics["avg_sentiment"],
            "mentions": metrics["mention_count"],
            "article_link": relevant_article.get("link", "") if relevant_article else "",
            "article_title": relevant_article.get("title", "") if relevant_article else "",
            "pricing": "Unknown",  # Could be extracted from articles
            "category": "SaaS Tool"
        })
    
    state["recommendations"] = recommendations
    
    logger.info(f"Generated {len(recommendations)} recommendations")
    
    return state


def build_workflow():
    """Build the LangGraph workflow."""
    workflow = StateGraph(AgentState)
    
    # Add nodes
    workflow.add_node("input", input_node)
    workflow.add_node("gather_data", gather_data_node)
    workflow.add_node("analyze_sentiment", analyze_sentiment_node)
    workflow.add_node("aggregate_recommendations", aggregate_recommendations_node)
    
    # Add edges
    workflow.set_entry_point("input")
    workflow.add_edge("input", "gather_data")
    workflow.add_edge("gather_data", "analyze_sentiment")
    workflow.add_edge("analyze_sentiment", "aggregate_recommendations")
    workflow.add_edge("aggregate_recommendations", END)
    
    app = workflow.compile()
    
    return app


def run_workflow(query: str) -> Dict:
    """Run the complete workflow."""
    import time
    start_time = time.time()
    
    app = build_workflow()
    
    initial_state = {
        "query": query,
        "articles": [],
        "jobs": [],
        "saas_mentions": [],
        "sentiment_scores": {},
        "recommendations": [],
        "execution_time": 0.0
    }
    
    # Run workflow
    final_state = app.invoke(initial_state)
    
    execution_time = time.time() - start_time
    final_state["execution_time"] = execution_time
    
    logger.info(f"Workflow completed in {execution_time:.2f}s")
    
    return final_state

