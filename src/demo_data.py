"""Demo data for offline testing."""
import random
from datetime import datetime, timedelta

# Sample SaaS tools for testing
DEMO_TOOLS = [
    "Notion", "Figma", "Canva", "Zapier", "Airtable",
    "Slack", "Trello", "Asana", "Monday", "Basecamp",
    "Stripe", "Shopify", "WordPress", "Webflow", "Squarespace",
    "Salesforce", "HubSpot", "Mailchimp", "ConvertKit", "Ghost"
]


def get_demo_articles(query: str = "") -> list:
    """Generate demo article data."""
    articles = []
    
    for tool in DEMO_TOOLS:
        if not query or query.lower() in tool.lower() or tool.lower() in query.lower():
            # Generate sentiment slightly positive
            sentiment = random.randint(50, 95)
            
            articles.append({
                "title": f"Best Practices for Using {tool} in 2025",
                "link": f"https://example.com/articles/{tool.lower()}",
                "summary": f"{tool} is revolutionizing the way teams collaborate. This comprehensive guide covers all the features you need to know.",
                "published": (datetime.now() - timedelta(days=random.randint(0, 30))).isoformat(),
                "source": "https://medium.com/feed/tag/saas",
                "sentiment": sentiment,
                "polarity": (sentiment / 50) - 1
            })
    
    return articles[:20]  # Limit to 20


def get_demo_jobs(query: str = "") -> list:
    """Generate demo job data."""
    job_titles = [
        "Senior Full Stack Developer",
        "Remote Graphic Designer",
        "Content Marketing Specialist",
        "UI/UX Designer",
        "Freelance Copywriter",
        "Web Developer",
        "Social Media Manager",
        "Product Manager"
    ]
    
    companies = [
        "Tech Corp", "Digital Agency", "StartupXYZ", "Remote Inc",
        "Creative Studio", "Marketing Pro", "Dev Solutions", "Design House"
    ]
    
    jobs = []
    for _ in range(15):
        title = random.choice(job_titles)
        company = random.choice(companies)
        
        if not query or query.lower() in title.lower():
            jobs.append({
                "title": title,
                "company": company,
                "description": f"We are looking for a talented {title} to join our team. Remote work available.",
                "source": "RemoteOK",
                "tags": ["remote", "full-time"]
            })
    
    return jobs


def get_demo_recommendations() -> list:
    """Generate demo recommendations."""
    recommendations = []
    
    for i, tool in enumerate(DEMO_TOOLS[:10], 1):
        recommendations.append({
            "tool": tool,
            "sentiment_score": random.randint(60, 95),
            "mentions": random.randint(5, 50),
            "article_link": f"https://example.com/articles/{tool.lower()}",
            "article_title": f"Why {tool} is Essential for Modern Teams",
            "pricing": "Freemium" if i % 2 == 0 else "Paid",
            "category": "SaaS Tool"
        })
    
    return recommendations

