"""
AI Research Agent - Main Streamlit Application
This agent takes a research topic and generates comprehensive reports using Groq LLM
"""

import streamlit as st
import time
from research_agent import ResearchAgent
from config import GROQ_API_KEY, MODEL_NAME

# Page configuration
st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
        .main-header {
            font-size: 2.5rem;
            color: #1f77e6;
            margin-bottom: 1rem;
        }
        .section-header {
            font-size: 1.5rem;
            color: #2c3e50;
            margin-top: 1.5rem;
            margin-bottom: 0.5rem;
            border-bottom: 2px solid #1f77e6;
            padding-bottom: 0.5rem;
        }
        .status-box {
            padding: 1rem;
            border-radius: 0.5rem;
            margin: 1rem 0;
        }
        .success-box {
            background-color: #d4edda;
            border: 1px solid #c3e6cb;
            color: #155724;
        }
        .error-box {
            background-color: #f8d7da;
            border: 1px solid #f5c6cb;
            color: #721c24;
        }
        .info-box {
            background-color: #d1ecf1;
            border: 1px solid #bee5eb;
            color: #0c5460;
        }
    </style>
""", unsafe_allow_html=True)

def main():
    # Header
    col1, col2 = st.columns([4, 1])
    with col1:
        st.markdown('<h1 class="main-header">🔬 AI Research Agent</h1>', unsafe_allow_html=True)
    with col2:
        st.image("https://via.placeholder.com/100/1f77e6/FFFFFF?text=AI", width=100)
    
    st.markdown("Generate comprehensive research reports on any topic using AI and web search")
    st.divider()
    
    # Sidebar configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        st.markdown("### LLM Settings")
        temperature = st.slider(
            "Temperature (Creativity)",
            min_value=0.0,
            max_value=2.0,
            value=0.7,
            step=0.1,
            help="Lower values = more focused, Higher values = more creative"
        )
        
        max_tokens = st.slider(
            "Max Tokens",
            min_value=500,
            max_value=4000,
            value=2000,
            step=100,
            help="Maximum length of the generated report"
        )
        
        st.markdown("### Search Settings")
        num_search_results = st.slider(
            "Search Results to Fetch",
            min_value=3,
            max_value=10,
            value=5,
            help="Number of web search results to use for research"
        )
        
        st.markdown("### About")
        st.info(
            f"**Model**: {MODEL_NAME}\n\n"
            "**Features**:\n"
            "- Web search via DuckDuckGo\n"
            "- AI-powered report generation\n"
            "- Customizable research parameters"
        )
    
    # Main content area
    st.markdown('<h2 class="section-header">📝 Enter Your Research Topic</h2>', unsafe_allow_html=True)
    
    # Create two columns for input and examples
    col1, col2 = st.columns([2, 1])
    
    with col1:
        research_topic = st.text_input(
            "Research Topic",
            placeholder="e.g., Impact of AI on Education in 2024",
            label_visibility="collapsed"
        )
    
    with col2:
        st.markdown("**Example Topics:**")
        st.caption("• AI in Healthcare")
        st.caption("• Climate Change Solutions")
        st.caption("• Quantum Computing Advances")
    
    # Session state for storing results
    if "report" not in st.session_state:
        st.session_state.report = None
    if "search_results" not in st.session_state:
        st.session_state.search_results = None
    if "is_generating" not in st.session_state:
        st.session_state.is_generating = False
    
    # Generate button
    col1, col2, col3 = st.columns(3)
    with col1:
        generate_btn = st.button(
            "🚀 Generate Research Report",
            type="primary",
            use_container_width=True,
            disabled=not research_topic or st.session_state.is_generating
        )
    
    with col2:
        clear_btn = st.button(
            "🗑️ Clear Results",
            use_container_width=True,
            disabled=st.session_state.is_generating
        )
    
    if clear_btn:
        st.session_state.report = None
        st.session_state.search_results = None
        st.rerun()
    
    # Main logic
    if generate_btn and research_topic:
        st.session_state.is_generating = True
        
        # Initialize agent
        agent = ResearchAgent(
            groq_api_key=GROQ_API_KEY,
            model_name=MODEL_NAME,
            temperature=temperature,
            max_tokens=max_tokens
        )
        
        # Progress indicators
        with st.spinner("🔍 Searching the web for information..."):
            try:
                # Fetch search results
                search_results = agent.search(research_topic, num_results=num_search_results)
                st.session_state.search_results = search_results
                
                if not search_results:
                    st.error("❌ No search results found. Please try a different topic.")
                    st.session_state.is_generating = False
                    return
                
                st.markdown('<div class="status-box info-box">✅ Found {} relevant sources</div>'.format(
                    len(search_results)), unsafe_allow_html=True)
                
            except Exception as e:
                st.error(f"❌ Search error: {str(e)}")
                st.session_state.is_generating = False
                return
        
        with st.spinner("✍️ Generating comprehensive report..."):
            try:
                # Generate report
                report = agent.generate_report(
                    topic=research_topic,
                    search_results=search_results
                )
                st.session_state.report = report
                
            except Exception as e:
                st.error(f"❌ Report generation error: {str(e)}")
                st.session_state.is_generating = False
                return
        
        st.session_state.is_generating = False
        st.rerun()
    
    # Display results if available
    if st.session_state.report:
        st.markdown('<h2 class="section-header">📊 Generated Report</h2>', unsafe_allow_html=True)
        
        # Display report with formatting
        st.markdown(st.session_state.report)
        
        # Download button
        st.download_button(
            label="📥 Download Report as Text",
            data=st.session_state.report,
            file_name=f"research_report_{research_topic[:30]}.txt",
            mime="text/plain"
        )
    
    if st.session_state.search_results:
        with st.expander("📚 View Search Sources", expanded=False):
            st.markdown('<h3 class="section-header">Sources Used</h3>', unsafe_allow_html=True)
            for i, result in enumerate(st.session_state.search_results, 1):
                st.markdown(f"""
                **Source {i}: {result.get('title', 'Unknown Title')}**
                - URL: {result.get('link', 'N/A')}
                - Snippet: {result.get('snippet', 'N/A')}
                """)
    
    # Footer
    st.divider()
    col1, col2, col3 = st.columns(3)
    with col1:
        st.caption("🚀 Powered by Groq LLM")
    with col2:
        st.caption("🔍 Web Search via DuckDuckGo")
    with col3:
        st.caption("⚙️ Built with Streamlit")

if __name__ == "__main__":
    # Validate API key
    if not GROQ_API_KEY:
        st.error("❌ GROQ_API_KEY not found. Please set it in your environment variables.")
        st.stop()
    
    main()
