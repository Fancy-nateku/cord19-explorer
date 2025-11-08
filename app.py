import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

# Page configuration
st.set_page_config(page_title="CORD-19 Explorer", layout="wide")

# Load data
@st.cache_data
def load_data():
    """Load the cleaned metadata"""
    try:
        df = pd.read_csv('cleaned_metadata.csv')
        return df
    except FileNotFoundError:
        st.error("Error: cleaned_metadata.csv not found. Please run Steps 1-2 first.")
        return None

# Load the dataset
df = load_data()

if df is not None:
    # Title and description
    st.title("🔬 CORD-19 Explorer")
    st.write("Interactive COVID-19 Research Papers Dashboard")
    st.write("---")
    
    # Sidebar filters
    st.sidebar.header("📊 Filters")
    
    # Year range slider
    year_min, year_max = st.sidebar.slider(
        "Year Range",
        min_value=2019,
        max_value=2022,
        value=(2019, 2022),
        step=1
    )
    
    # Top 10 journals for dropdown
    top_10_journals = df['journal'].value_counts().head(10).index.tolist()
    selected_journal = st.sidebar.selectbox(
        "Filter by Journal (Top 10)",
        options=["All"] + top_10_journals
    )
    
    # Top 5 sources for multiselect
    source_cols = [col for col in df.columns if 'source' in col.lower()]
    if source_cols:
        source_col = source_cols[0]
        top_5_sources = df[source_col].value_counts().head(5).index.tolist()
        selected_sources = st.sidebar.multiselect(
            "Filter by Source (Top 5)",
            options=top_5_sources,
            default=top_5_sources
        )
    else:
        selected_sources = []
        source_col = None
    
    # Apply filters
    df_filtered = df[df['year'].between(year_min, year_max)]
    
    if selected_journal != "All":
        df_filtered = df_filtered[df_filtered['journal'] == selected_journal]
    
    if source_col and selected_sources:
        df_filtered = df_filtered[df_filtered[source_col].isin(selected_sources)]
    
    # Main content
    # Metrics row
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("📄 Total Papers", f"{len(df_filtered):,}")
    
    with col2:
        avg_words = df_filtered['abstract_word_count'].mean()
        st.metric("📝 Avg Abstract Words", f"{avg_words:.0f}")
    
    with col3:
        unique_journals = df_filtered['journal'].nunique()
        st.metric("📚 Unique Journals", f"{unique_journals:,}")
    
    st.write("---")
    
    # Data preview
    st.subheader("📋 Data Preview")
    display_cols = ['title', 'journal', 'year', 'abstract_word_count']
    st.dataframe(
        df_filtered[display_cols].head(10),
        width = 'stretch',
        hide_index=True
    )
    
    st.write("---")
    
    # Visualizations
    st.subheader("📈 Visualizations")
    
    # Two columns for plots
    viz_col1, viz_col2 = st.columns(2)
    
    with viz_col1:
        st.write("**Publications by Year**")
        year_counts = df_filtered['year'].value_counts().sort_index()
        
        fig1, ax1 = plt.subplots(figsize=(8, 5))
        ax1.bar(year_counts.index, year_counts.values, color='steelblue')
        ax1.set_xlabel('Year')
        ax1.set_ylabel('Number of Publications')
        ax1.set_title('Publications Over Time')
        ax1.grid(True, alpha=0.3)
        st.pyplot(fig1)
    
    with viz_col2:
        st.write("**Top 10 Journals**")
        top_journals = df_filtered['journal'].value_counts().head(10)
        
        fig2, ax2 = plt.subplots(figsize=(8, 5))
        ax2.barh(range(len(top_journals)), top_journals.values)
        ax2.set_yticks(range(len(top_journals)))
        ax2.set_yticklabels(top_journals.index, fontsize=8)
        ax2.set_xlabel('Number of Publications')
        ax2.set_title('Top Journals')
        ax2.invert_yaxis()
        st.pyplot(fig2)
    
    # Full width plots
    viz_col3, viz_col4 = st.columns(2)
    
    with viz_col3:
        st.write("**Common Title Words**")
        
        # Process titles
        stopwords = ['the', 'and', 'of', 'to', 'in', 'a', 'for', 'on', 'with', 
                     'by', 'is', 'are', 'or', 'an', 'as', 'at', 'be', 'this', 
                     'that', 'from']
        
        all_titles = ' '.join(df_filtered['title'].dropna().astype(str).tolist())
        words = all_titles.lower().split()
        filtered_words = [word for word in words 
                          if word not in stopwords and len(word) >= 4]
        
        word_counts = Counter(filtered_words)
        top_20_words = dict(word_counts.most_common(20))
        
        fig3, ax3 = plt.subplots(figsize=(8, 5))
        words_list = list(top_20_words.keys())
        counts_list = list(top_20_words.values())
        
        ax3.bar(range(len(words_list)), counts_list, color='coral')
        ax3.set_xticks(range(len(words_list)))
        ax3.set_xticklabels(words_list, rotation=45, ha='right', fontsize=7)
        ax3.set_ylabel('Frequency')
        ax3.set_title('Common Title Words')
        st.pyplot(fig3)
    
    with viz_col4:
        if source_col:
            st.write("**Top 5 Sources Distribution**")
            top_sources = df_filtered[source_col].value_counts().head(5)
            
            fig4, ax4 = plt.subplots(figsize=(8, 5))
            ax4.pie(top_sources.values, labels=top_sources.index, 
                    autopct='%1.1f%%', startangle=90)
            ax4.set_title('Top Sources')
            st.pyplot(fig4)
    
    # Footer
    st.write("---")
    st.caption(f"Displaying {len(df_filtered):,} papers from {len(df):,} total papers")
    st.caption("Run with: `streamlit run app.py`")

else:
    st.error("Unable to load data. Please ensure cleaned_metadata.csv exists.")