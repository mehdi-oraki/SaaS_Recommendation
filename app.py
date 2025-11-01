"""Main Streamlit application."""
import streamlit as st
import os
from src.workflow import run_workflow
from src.demo_data import get_demo_articles, get_demo_jobs, get_demo_recommendations, DEMO_TOOLS
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

st.set_page_config(
    page_title="SaaS Advisor",
    page_icon="🚀",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main .block-container {
        padding-top: 2rem;
    }
    .stMarkdown h1 {
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)


def main():
    """Main application entry point."""
    # Header
    st.markdown('<h1 style="text-align:center;">🚀 SaaS Advisor</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align:center; font-size:1.2em; color:#666;">Discover the Best SaaS Tools for Your Online Gig</p>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Sidebar
    with st.sidebar:
        st.header("🔍 Search Options")
        
        query = st.text_input(
            "What's your online economy role?",
            placeholder="e.g., freelance graphic design, remote developer, online marketer",
            help="Enter keywords related to your work or the tools you're looking for"
        )
        
        role_type = st.selectbox(
            "Role Category",
            ["All", "Writer", "Developer", "Designer", "Marketer", "Other"]
        )
        
        budget = st.slider(
            "Budget Range ($/month)",
            min_value=0,
            max_value=500,
            value=(0, 200),
            step=10
        )
        
        emerging_only = st.checkbox("Show only emerging tools (trending)")
        
        demo_mode = st.checkbox("🎭 Use demo data (offline mode)", help="Use sample data for testing without internet")
        
        search_button = st.button("🔍 Get Recommendations", type="primary", use_container_width=True)
    
    # Main content
    if search_button and query:
        with st.spinner("🔎 Analyzing data from Medium, HackerNews, and IndieHackers..."):
            try:
                # Check if demo mode is enabled
                if demo_mode:
                    # Use demo data for offline testing
                    result = {
                        "query": query,
                        "articles": get_demo_articles(query),
                        "jobs": get_demo_jobs(query),
                        "recommendations": get_demo_recommendations(),
                        "execution_time": 0.5
                    }
                else:
                    # Run actual workflow
                    result = run_workflow(query)
                
                # Display results
                display_results(result, emerging_only)
                
            except Exception as e:
                st.error(f"Error processing your request: {e}")
                st.info("💡 Try enabling 'Demo Mode' for offline testing!")
                import traceback
                st.code(traceback.format_exc())
    
    elif not query:
        # Welcome message
        st.info("👈 Enter your role or keywords in the sidebar to get started!")
        
        # Example queries
        st.markdown("### 💡 Try these example searches:")
        examples = [
            "freelance graphic design tools",
            "remote developer productivity",
            "online marketing software",
            "no-code website builder",
            "project management for freelancers"
        ]
        
        for example in examples:
            if st.button(f"🔍 {example}", key=example, use_container_width=True):
                st.session_state.example_query = example
                st.rerun()
        
        if "example_query" in st.session_state:
            st.info(f"Searching for: {st.session_state.example_query}")


def display_results(result: dict, emerging_only: bool = False):
    """Display recommendations and insights."""
    recommendations = result.get("recommendations", [])
    articles = result.get("articles", [])
    execution_time = result.get("execution_time", 0)
    
    # Filter emerging tools if requested
    if emerging_only:
        # Consider tools with high mentions as emerging
        recommendations = [r for r in recommendations if r["mentions"] >= 3]
    
    # Execution stats
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Execution Time", f"{execution_time:.2f}s")
    with col2:
        st.metric("Articles Analyzed", len(articles))
    with col3:
        st.metric("Recommendations", len(recommendations))
    
    st.markdown("---")
    
    # Tabs
    tab1, tab2, tab3 = st.tabs(["📊 Recommendations", "📰 Insights", "📈 Raw Data"])
    
    # Recommendations tab
    with tab1:
        if recommendations:
            st.markdown("### 🏆 Top SaaS Tool Recommendations")
            
            for idx, rec in enumerate(recommendations, 1):
                with st.container():
                    col1, col2 = st.columns([3, 1])
                    
                    with col1:
                        # Sentiment emoji
                        sentiment = rec["sentiment_score"]
                        if sentiment >= 70:
                            emoji = "🔥"
                        elif sentiment >= 50:
                            emoji = "✅"
                        else:
                            emoji = "⚠️"
                        
                        st.markdown(f"#### {emoji} {idx}. {rec['tool']}")
                        st.markdown(f"**Mentions:** {rec['mentions']} | **Sentiment:** {sentiment}%")
                        
                        if rec["article_title"]:
                            st.markdown(f"📝 [{rec['article_title']}]({rec['article_link']})")
                    
                    with col2:
                        st.metric("Score", sentiment)
                    
                    st.markdown("---")
        else:
            st.warning("No recommendations found. Try different keywords!")
    
    # Insights tab
    with tab2:
        if articles:
            st.markdown("### 📰 Latest Articles & Insights")
            
            # Show top articles by sentiment
            sorted_articles = sorted(articles, key=lambda x: x.get("sentiment", 0), reverse=True)
            
            for article in sorted_articles[:10]:
                sentiment = article.get("sentiment", 50)
                
                col1, col2 = st.columns([4, 1])
                with col1:
                    st.markdown(f"**{article['title']}**")
                    st.markdown(f"🔗 [Read more]({article['link']})")
                with col2:
                    st.metric("", f"{sentiment}%")
                
                st.markdown("---")
        else:
            st.info("No articles found.")
    
    # Raw data tab
    with tab3:
        st.json(result)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align:center; color:#666; font-size:0.9em;'>
        ℹ️ Data aggregated from public RSS feeds (Medium, HackerNews, IndieHackers). 
        Use at your own discretion.
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()

