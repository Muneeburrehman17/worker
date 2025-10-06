import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json
import hashlib
import time
import re
from collections import Counter
import base64

# Page Configuration
st.set_page_config(
    page_title="SmartDoc AI Pro",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .feature-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 8px;
        color: white;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'documents' not in st.session_state:
    st.session_state.documents = []
if 'analysis_history' not in st.session_state:
    st.session_state.analysis_history = []
if 'user_profile' not in st.session_state:
    st.session_state.user_profile = {'name': 'User', 'total_docs': 0, 'total_analysis': 0}

# Header
st.markdown("""
<div class="main-header">
    <h1>🚀 SmartDoc AI Pro</h1>
    <p>Advanced Document Analysis & AI Assistant Platform</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://via.placeholder.com/200x100/667eea/white?text=SmartDoc+AI", width=200)
    
    st.markdown("### 👤 User Profile")
    user_name = st.text_input("Your Name", value=st.session_state.user_profile['name'])
    st.session_state.user_profile['name'] = user_name
    
    st.markdown("### 📊 Statistics")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Documents", st.session_state.user_profile['total_docs'])
    with col2:
        st.metric("Analysis", st.session_state.user_profile['total_analysis'])
    
    st.markdown("### 🎛️ Settings")
    analysis_mode = st.selectbox("Analysis Mode", ["Quick", "Detailed", "Professional"])
    language = st.selectbox("Language", ["English", "Urdu", "Hindi"])
    
    if st.button("🗑️ Clear All Data"):
        st.session_state.documents = []
        st.session_state.analysis_history = []
        st.session_state.user_profile = {'name': user_name, 'total_docs': 0, 'total_analysis': 0}
        st.success("Data cleared!")

# Main Content Tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs(["📄 Document Analysis", "🤖 AI Chat", "📊 Analytics", "🔍 Search", "⚙️ Tools"])

with tab1:
    st.markdown("### 📄 Smart Document Analyzer")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # File Upload
        uploaded_file = st.file_uploader(
            "Upload Document", 
            type=['txt', 'pdf', 'docx', 'csv'],
            help="Supported formats: TXT, PDF, DOCX, CSV"
        )
        
        # Text Input
        text_input = st.text_area(
            "Or paste your text here:",
            height=200,
            placeholder="Enter your text for analysis..."
        )
        
        if st.button("🔍 Analyze Document", type="primary"):
            if uploaded_file or text_input:
                with st.spinner("Analyzing document..."):
                    # Simulate analysis
                    time.sleep(2)
                    
                    content = text_input if text_input else f"Content from {uploaded_file.name}"
                    
                    # Analysis results
                    analysis = {
                        'timestamp': datetime.now(),
                        'content': content,
                        'word_count': len(content.split()),
                        'char_count': len(content),
                        'sentences': len(content.split('.')),
                        'readability': 'Good',
                        'sentiment': 'Positive',
                        'key_topics': ['Technology', 'Innovation', 'Development']
                    }
                    
                    st.session_state.analysis_history.append(analysis)
                    st.session_state.user_profile['total_analysis'] += 1
                    
                    st.success("✅ Analysis completed!")
                    
                    # Display results
                    col_a, col_b, col_c = st.columns(3)
                    with col_a:
                        st.metric("Words", analysis['word_count'])
                    with col_b:
                        st.metric("Characters", analysis['char_count'])
                    with col_c:
                        st.metric("Sentences", analysis['sentences'])
                    
                    st.markdown("#### 📋 Analysis Summary")
                    st.info(f"**Readability:** {analysis['readability']}")
                    st.info(f"**Sentiment:** {analysis['sentiment']}")
                    st.info(f"**Key Topics:** {', '.join(analysis['key_topics'])}")
    
    with col2:
        st.markdown("#### 🎯 Quick Actions")
        
        if st.button("📝 Generate Summary"):
            st.info("Summary generation feature activated!")
        
        if st.button("🔤 Extract Keywords"):
            st.info("Keyword extraction in progress...")
        
        if st.button("🌐 Translate"):
            st.info("Translation service ready!")
        
        if st.button("📊 Create Report"):
            st.info("Report generation started!")

with tab2:
    st.markdown("### 🤖 AI Assistant Chat")
    
    # Chat Interface
    if 'chat_messages' not in st.session_state:
        st.session_state.chat_messages = [
            {"role": "assistant", "content": f"Hello {user_name}! I'm your AI assistant. How can I help you today?"}
        ]
    
    # Display chat history
    for message in st.session_state.chat_messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask me anything..."):
        st.session_state.chat_messages.append({"role": "user", "content": prompt})
        
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # AI Response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                time.sleep(1)
                
                # Smart responses based on keywords
                if any(word in prompt.lower() for word in ['analyze', 'analysis', 'document']):
                    response = "I can help you analyze documents! Upload a file in the Document Analysis tab or paste text there for detailed analysis."
                elif any(word in prompt.lower() for word in ['help', 'how', 'what']):
                    response = "I'm here to help! I can analyze documents, answer questions, provide insights, and assist with various tasks. What would you like to do?"
                elif any(word in prompt.lower() for word in ['time', 'date']):
                    response = f"Current time is {datetime.now().strftime('%H:%M:%S')} on {datetime.now().strftime('%Y-%m-%d')}"
                else:
                    response = f"You asked: '{prompt}'\n\nI understand your query and I'm processing it. This is a professional AI assistant designed to help with document analysis, data insights, and various tasks. How else can I assist you?"
                
                st.markdown(response)
        
        st.session_state.chat_messages.append({"role": "assistant", "content": response})

with tab3:
    st.markdown("### 📊 Analytics Dashboard")
    
    if st.session_state.analysis_history:
        # Create sample data for visualization
        dates = [analysis['timestamp'].date() for analysis in st.session_state.analysis_history]
        word_counts = [analysis['word_count'] for analysis in st.session_state.analysis_history]
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Line chart
            fig_line = px.line(
                x=dates, 
                y=word_counts,
                title="Document Word Count Trend",
                labels={'x': 'Date', 'y': 'Word Count'}
            )
            st.plotly_chart(fig_line, use_container_width=True)
        
        with col2:
            # Bar chart
            sentiment_data = [analysis['sentiment'] for analysis in st.session_state.analysis_history]
            sentiment_counts = Counter(sentiment_data)
            
            fig_bar = px.bar(
                x=list(sentiment_counts.keys()),
                y=list(sentiment_counts.values()),
                title="Sentiment Analysis Distribution"
            )
            st.plotly_chart(fig_bar, use_container_width=True)
        
        # Data table
        st.markdown("#### 📋 Analysis History")
        df = pd.DataFrame([
            {
                'Date': analysis['timestamp'].strftime('%Y-%m-%d %H:%M'),
                'Words': analysis['word_count'],
                'Sentiment': analysis['sentiment'],
                'Readability': analysis['readability']
            }
            for analysis in st.session_state.analysis_history
        ])
        st.dataframe(df, use_container_width=True)
    else:
        st.info("📈 No analysis data yet. Analyze some documents to see analytics!")

with tab4:
    st.markdown("### 🔍 Smart Search")
    
    search_query = st.text_input("🔎 Search in your documents:", placeholder="Enter search terms...")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        search_type = st.selectbox("Search Type", ["Content", "Keywords", "Sentiment"])
    with col2:
        date_filter = st.date_input("From Date", datetime.now() - timedelta(days=30))
    with col3:
        if st.button("🔍 Search"):
            st.info("Search functionality activated!")
    
    if search_query:
        st.markdown("#### 🎯 Search Results")
        # Mock search results
        results = [
            {"title": "Document Analysis #1", "relevance": "95%", "date": "2024-01-15"},
            {"title": "Text Analysis Report", "relevance": "87%", "date": "2024-01-14"},
            {"title": "Content Summary", "relevance": "76%", "date": "2024-01-13"}
        ]
        
        for result in results:
            with st.expander(f"📄 {result['title']} - Relevance: {result['relevance']}"):
                st.write(f"Date: {result['date']}")
                st.write("Sample content matching your search query...")

with tab5:
    st.markdown("### ⚙️ Professional Tools")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 🛠️ Text Tools")
        
        tool_text = st.text_area("Input Text:", height=150)
        
        if st.button("🔤 Word Count"):
            if tool_text:
                words = len(tool_text.split())
                chars = len(tool_text)
                st.success(f"Words: {words}, Characters: {chars}")
        
        if st.button("🔄 Text Transform"):
            if tool_text:
                st.text_area("Uppercase:", tool_text.upper(), height=100)
                st.text_area("Lowercase:", tool_text.lower(), height=100)
        
        if st.button("📊 Text Statistics"):
            if tool_text:
                sentences = len(tool_text.split('.'))
                paragraphs = len(tool_text.split('\n\n'))
                st.json({
                    "sentences": sentences,
                    "paragraphs": paragraphs,
                    "avg_words_per_sentence": len(tool_text.split()) / max(sentences, 1)
                })
    
    with col2:
        st.markdown("#### 📈 Data Tools")
        
        if st.button("📊 Generate Sample Data"):
            sample_data = pd.DataFrame({
                'Date': pd.date_range('2024-01-01', periods=10),
                'Value': [i*10 + 50 for i in range(10)],
                'Category': ['A', 'B'] * 5
            })
            st.dataframe(sample_data)
        
        if st.button("📋 Export Analysis"):
            if st.session_state.analysis_history:
                st.download_button(
                    "💾 Download CSV",
                    data="Date,Words,Sentiment\n" + "\n".join([
                        f"{a['timestamp']},{a['word_count']},{a['sentiment']}" 
                        for a in st.session_state.analysis_history
                    ]),
                    file_name="analysis_report.csv",
                    mime="text/csv"
                )
        
        if st.button("🎨 Theme Generator"):
            st.color_picker("Choose Theme Color", "#667eea")

# Footer
st.markdown("---")
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("**🚀 SmartDoc AI Pro**")
with col2:
    st.markdown("Made with ❤️ using Streamlit")
with col3:
    st.markdown(f"**User:** {user_name}")