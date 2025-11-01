"""Data collection from RSS feeds and job boards."""
import asyncio
import feedparser
import aiohttp
from bs4 import BeautifulSoup
from typing import List, Dict
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

# Free RSS feed sources
RSS_FEEDS = {
    "medium": "https://medium.com/feed/tag/saas",
    "hackernews": "https://news.ycombinator.com/rss",
    "indiehackers": "https://www.indiehackers.com/feed.xml"
}

# Job board sources (permitted scraping)
JOB_BOARDS = {
    "remote_jobs": "https://remoteok.com/api",
    "daily_remote": "https://www.dailyremote.com/top-rss-feeds.xml"
}


async def fetch_rss_feed(feed_url: str, timeout: int = 5) -> List[Dict]:
    """Fetch and parse RSS feed."""
    try:
        feed = feedparser.parse(feed_url)
        articles = []
        
        for entry in feed.entries[:20]:  # Limit to 20 articles per feed
            articles.append({
                "title": entry.get("title", ""),
                "link": entry.get("link", ""),
                "summary": entry.get("summary", ""),
                "published": entry.get("published", ""),
                "source": feed_url
            })
        
        logger.info(f"Fetched {len(articles)} articles from {feed_url}")
        return articles
    
    except Exception as e:
        logger.error(f"Error fetching RSS feed {feed_url}: {e}")
        return []


async def fetch_all_feeds(query: str = "") -> List[Dict]:
    """Fetch all RSS feeds in parallel."""
    tasks = [fetch_rss_feed(url) for url in RSS_FEEDS.values()]
    results = await asyncio.gather(*tasks, return_exceptions=True)
    
    all_articles = []
    for result in results:
        if isinstance(result, list):
            all_articles.extend(result)
    
    # Filter by query if provided
    if query:
        filtered = []
        query_lower = query.lower()
        for article in all_articles:
            if query_lower in article["title"].lower() or query_lower in article["summary"].lower():
                filtered.append(article)
        return filtered
    
    return all_articles


async def scrape_job_boards(query: str = "") -> List[Dict]:
    """Scrape permitted job boards for relevant positions."""
    jobs = []
    
    try:
        async with aiohttp.ClientSession() as session:
            # Try RemoteOK API
            url = "https://remoteok.com/api"
            async with session.get(url, timeout=aiohttp.ClientTimeout(total=5)) as response:
                if response.status == 200:
                    data = await response.json()
                    if isinstance(data, list):
                        for job in data[:30]:  # Limit results
                            if isinstance(job, dict) and job.get("id"):
                                jobs.append({
                                    "title": job.get("position", ""),
                                    "company": job.get("company", ""),
                                    "description": str(job.get("description", ""))[:500],
                                    "source": "RemoteOK",
                                    "tags": job.get("tags", [])
                                })
        
    except Exception as e:
        logger.warning(f"Error scraping job boards: {e}")
    
    # Filter by query if provided
    if query:
        query_lower = query.lower()
        filtered = []
        for job in jobs:
            if query_lower in job["title"].lower() or query_lower in job["description"].lower():
                filtered.append(job)
        return filtered
    
    return jobs


def extract_saas_mentions(text: str) -> List[str]:
    """Extract potential SaaS tool names from text."""
    # Simple extraction - look for capitalized words or common SaaS patterns
    import re
    saas_mentions = []
    
    # Pattern for common SaaS names (capitalized, 2-3 words)
    patterns = [
        r'\b[A-Z][a-z]+ [A-Z][a-z]+\b',  # "Tool Name"
        r'\b[A-Z][a-z]{3,15}\b',  # Single capitalized word
    ]
    
    for pattern in patterns:
        matches = re.findall(pattern, text)
        saas_mentions.extend(matches)
    
    return list(set(saas_mentions))  # Remove duplicates

