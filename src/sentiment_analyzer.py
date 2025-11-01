"""Sentiment analysis using TextBlob."""
from textblob import TextBlob
from typing import List, Dict
import logging

logger = logging.getLogger(__name__)


def analyze_sentiment(text: str) -> float:
    """
    Analyze sentiment of text using TextBlob.
    Returns score from -1 (negative) to 1 (positive).
    """
    try:
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        return polarity
    except Exception as e:
        logger.error(f"Error in sentiment analysis: {e}")
        return 0.0


def normalize_sentiment(score: float) -> int:
    """
    Normalize sentiment score from -1,1 to 0-100 scale.
    """
    return int((score + 1) * 50)


def analyze_article_sentiment(articles: List[Dict]) -> List[Dict]:
    """Analyze sentiment for a list of articles."""
    analyzed = []
    
    for article in articles:
        text = f"{article.get('title', '')} {article.get('summary', '')}"
        sentiment = analyze_sentiment(text)
        normalized = normalize_sentiment(sentiment)
        
        article_copy = article.copy()
        article_copy['sentiment'] = normalized
        article_copy['polarity'] = sentiment
        
        analyzed.append(article_copy)
    
    return analyzed


def aggregate_tool_sentiment(articles: List[Dict], tools: List[str]) -> Dict[str, Dict]:
    """
    Aggregate sentiment scores for specific tools.
    Returns dict mapping tool name to sentiment metrics.
    """
    tool_scores = {}
    
    for tool in tools:
        mentions = []
        for article in articles:
            text = f"{article.get('title', '')} {article.get('summary', '')}"
            if tool.lower() in text.lower():
                mentions.append(article.get('sentiment', 50))
        
        if mentions:
            tool_scores[tool] = {
                'avg_sentiment': sum(mentions) / len(mentions),
                'mention_count': len(mentions),
                'max_sentiment': max(mentions),
                'min_sentiment': min(mentions)
            }
    
    return tool_scores

