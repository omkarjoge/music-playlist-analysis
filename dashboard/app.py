import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
from datetime import datetime

# ============ Page Configuration ============
st.set_page_config(
    page_title="🎵 Playlist Analysis",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
    <style>
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: #1a1a1a;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .metric-value {
        font-size: 32px;
        font-weight: bold;
        margin: 10px 0;
    }
    .metric-label {
        font-size: 14px;
        opacity: 0.9;
    }
    </style>
""", unsafe_allow_html=True)

# ============ Load Data ============
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
data_dir = os.path.join(project_root, "data", "processed")

@st.cache_data
def load_data():
    df = pd.read_csv(os.path.join(data_dir, "cleaned_data.csv"))
    df['date'] = pd.to_datetime(df['date'])
    song_features = pd.read_csv(os.path.join(data_dir, "song_features.csv"))
    artist_features = pd.read_csv(os.path.join(data_dir, "artist_features.csv"))
    return df, song_features, artist_features

df, song_features, artist_features = load_data()

# ============ Header ============
st.markdown("# 🎵 US Top 50 Playlist Analysis Dashboard")
st.markdown("Explore trends, statistics, and insights from the US Top 50 music playlist")

# ============ Sidebar Filters ============
st.sidebar.markdown("## 🎛️ Filters & Options")

# Date range filter
date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(df['date'].min().date(), df['date'].max().date()),
    min_value=df['date'].min().date(),
    max_value=df['date'].max().date()
)

# Filter data by date
df_filtered = df[(df['date'] >= pd.Timestamp(date_range[0])) & (df['date'] <= pd.Timestamp(date_range[1]))]

# Artist filter
artists = ["All Artists"] + sorted(df_filtered['artist'].unique().tolist())
selected_artist = st.sidebar.selectbox("Select Artist", artists)

if selected_artist != "All Artists":
    df_filtered = df_filtered[df_filtered['artist'] == selected_artist]

# ============ Key Metrics ============
st.markdown("## 📊 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Records",
        f"{len(df_filtered):,}",
        delta=None,
        help="Total number of playlist entries"
    )

with col2:
    st.metric(
        "Unique Songs",
        f"{df_filtered['song'].nunique():,}",
        delta=None,
        help="Number of unique songs in data"
    )

with col3:
    st.metric(
        "Unique Artists",
        f"{df_filtered['artist'].nunique():,}",
        delta=None,
        help="Number of unique artists"
    )

with col4:
    avg_popularity = df_filtered['popularity'].mean()
    st.metric(
        "Avg Popularity",
        f"{avg_popularity:.1f}",
        delta=None,
        help="Average popularity score"
    )

st.markdown("---")

# ============ Tab Navigation ============
tab1, tab2, tab3, tab4 = st.tabs(["📈 Overview", "🎵 Songs", "👨‍🎤 Artists", "📊 Analytics"])

# ============ TAB 1: OVERVIEW ============
with tab1:
    st.markdown("### Temporal Trends")
    
    col_left, col_right = st.columns(2)
    
    with col_left:
        # Songs over time
        songs_per_day = df_filtered.groupby('date')['song'].nunique().reset_index()
        fig_timeline = px.line(
            songs_per_day,
            x='date',
            y='song',
            title="📅 New Songs Per Day",
            labels={'song': 'Number of Songs', 'date': 'Date'},
            line_shape="spline"
        )
        fig_timeline.update_traces(line=dict(color='#667eea', width=3))
        fig_timeline.update_layout(hovermode='x unified', height=400)
        st.plotly_chart(fig_timeline, use_container_width=True)
    
    with col_right:
        # Average popularity over time
        pop_over_time = df_filtered.groupby('date')['popularity'].mean().reset_index()
        fig_pop = px.line(
            pop_over_time,
            x='date',
            y='popularity',
            title="⭐ Average Popularity Trend",
            labels={'popularity': 'Avg Popularity', 'date': 'Date'},
            line_shape="spline"
        )
        fig_pop.update_traces(line=dict(color='#f093fb', width=3))
        fig_pop.update_layout(hovermode='x unified', height=400)
        st.plotly_chart(fig_pop, use_container_width=True)
    
    # Position distribution
    st.markdown("### Position Distribution")
    fig_pos = px.histogram(
        df_filtered,
        x='position',
        nbins=50,
        title="🏆 Song Position Distribution",
        labels={'position': 'Chart Position', 'count': 'Frequency'},
        color_discrete_sequence=['#667eea']
    )
    fig_pos.update_layout(height=400, hovermode='x unified')
    st.plotly_chart(fig_pos, use_container_width=True)

# ============ TAB 2: SONGS ============
with tab2:
    st.markdown("### 🎵 Top Songs Analysis")
    
    col_left, col_right = st.columns(2)
    
    with col_left:
        # Top songs by longevity
        top_songs = song_features.sort_values('days_on_chart', ascending=False).head(15)
        fig_longevity = px.bar(
            top_songs,
            x='days_on_chart',
            y='song',
            orientation='h',
            title="⏱️ Top 15 Songs by Chart Longevity",
            labels={'days_on_chart': 'Days on Chart', 'song': 'Song'},
            color='days_on_chart',
            color_continuous_scale='Viridis'
        )
        fig_longevity.update_layout(height=500, showlegend=False)
        st.plotly_chart(fig_longevity, use_container_width=True)
    
    with col_right:
        # Best rank achieved
        top_rank = song_features.sort_values('best_rank', ascending=True).head(15)
        fig_rank = px.bar(
            top_rank,
            x='best_rank',
            y='song',
            orientation='h',
            title="🥇 Top 15 Songs by Best Chart Position",
            labels={'best_rank': 'Best Rank', 'song': 'Song'},
            color='best_rank',
            color_continuous_scale=['#FFD700', '#FFA500', '#FF6B6B']
        )
        fig_rank.update_layout(height=500, showlegend=False)
        st.plotly_chart(fig_rank, use_container_width=True)
    
    # Popularity vs Volatility
    st.markdown("### Song Characteristics")
    fig_scatter = px.scatter(
        song_features,
        x='avg_popularity',
        y='rank_volatility',
        size='days_on_chart',
        hover_data=['song', 'best_rank'],
        title="📊 Popularity vs Rank Volatility (Size = Days on Chart)",
        labels={'avg_popularity': 'Average Popularity', 'rank_volatility': 'Rank Volatility'},
        color='best_rank',
        color_continuous_scale='RdYlGn_r'
    )
    fig_scatter.update_layout(height=500)
    st.plotly_chart(fig_scatter, use_container_width=True)

# ============ TAB 3: ARTISTS ============
with tab3:
    st.markdown("### 👨‍🎤 Artist Statistics")
    
    col_left, col_right = st.columns(2)
    
    with col_left:
        # Top artists by appearances
        top_artists = artist_features.sort_values('total_appearances', ascending=False).head(15)
        fig_artists = px.bar(
            top_artists,
            x='total_appearances',
            y='artist',
            orientation='h',
            title="📊 Top 15 Artists by Chart Appearances",
            labels={'total_appearances': 'Total Appearances', 'artist': 'Artist'},
            color='total_appearances',
            color_continuous_scale='Blues'
        )
        fig_artists.update_layout(height=500, showlegend=False)
        st.plotly_chart(fig_artists, use_container_width=True)
    
    with col_right:
        # Artists by unique songs
        unique_songs = artist_features.sort_values('unique_songs', ascending=False).head(15)
        fig_songs = px.bar(
            unique_songs,
            x='unique_songs',
            y='artist',
            orientation='h',
            title="🎵 Top 15 Artists by Unique Songs",
            labels={'unique_songs': 'Unique Songs', 'artist': 'Artist'},
            color='unique_songs',
            color_continuous_scale='Purples'
        )
        fig_songs.update_layout(height=500, showlegend=False)
        st.plotly_chart(fig_songs, use_container_width=True)
    
    # Artist comparison
    st.markdown("### Compare Artists")
    compare_artists = st.multiselect(
        "Select artists to compare",
        artist_features['artist'].unique(),
        default=artist_features.nlargest(3, 'total_appearances')['artist'].tolist()[:2]
    )
    
    if compare_artists:
        comparison_data = artist_features[artist_features['artist'].isin(compare_artists)].sort_values('total_appearances', ascending=False)
        
        # Create two side-by-side charts
        col_a, col_b = st.columns(2)
        
        with col_a:
            fig_appear = px.bar(
                comparison_data,
                x='artist',
                y='total_appearances',
                title="📊 Total Appearances",
                color='total_appearances',
                color_continuous_scale='Blues',
                labels={'total_appearances': 'Count', 'artist': 'Artist'}
            )
            fig_appear.update_layout(height=350, showlegend=False)
            st.plotly_chart(fig_appear, use_container_width=True)
        
        with col_b:
            fig_unique = px.bar(
                comparison_data,
                x='artist',
                y='unique_songs',
                title="🎵 Unique Songs",
                color='unique_songs',
                color_continuous_scale='Purples',
                labels={'unique_songs': 'Count', 'artist': 'Artist'}
            )
            fig_unique.update_layout(height=350, showlegend=False)
            st.plotly_chart(fig_unique, use_container_width=True)

# ============ TAB 4: ANALYTICS ============
with tab4:
    st.markdown("### 📈 Detailed Analytics")
    
    col_left, col_right = st.columns(2)
    
    with col_left:
        # Popularity distribution
        fig_pop_dist = px.histogram(
            df_filtered,
            x='popularity',
            nbins=30,
            title="📊 Popularity Score Distribution",
            labels={'popularity': 'Popularity Score', 'count': 'Frequency'},
            color_discrete_sequence=['#764ba2']
        )
        fig_pop_dist.update_layout(height=400)
        st.plotly_chart(fig_pop_dist, use_container_width=True)
    
    with col_right:
        # Explicit vs Non-explicit
        explicit_data = df_filtered['is_explicit'].value_counts().reset_index()
        explicit_data.columns = ['Explicit', 'Count']
        explicit_data['Explicit'] = explicit_data['Explicit'].map({True: '🔞 Explicit', False: '✅ Clean'})
        fig_explicit = px.pie(
            explicit_data,
            values='Count',
            names='Explicit',
            title="🔞 Explicit vs Clean Songs",
            color_discrete_sequence=['#FF6B6B', '#4ECDC4']
        )
        fig_explicit.update_layout(height=400)
        st.plotly_chart(fig_explicit, use_container_width=True)
    
    # Duration analysis
    st.markdown("### ⏱️ Song Duration Analysis")
    fig_duration = px.box(
        df_filtered,
        y='duration_min',
        title="🎼 Song Duration Distribution",
        labels={'duration_min': 'Duration (minutes)'},
        color_discrete_sequence=['#667eea']
    )
    fig_duration.update_layout(height=300)
    st.plotly_chart(fig_duration, use_container_width=True)

# ============ Footer ============
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666; font-size: 12px;'>
    🎵 Dashboard built with Streamlit | Data last updated: """ + df['date'].max().strftime('%B %d, %Y') + """
    </div>
    """,
    unsafe_allow_html=True
)