
from logo import render_logo
import html
from datetime import datetime, timezone
from urllib.parse import urlparse

import pandas as pd
import plotly.express as px
import streamlit as st

from analytics import get_trending_keywords

from database import (
    create_database,
    save_article,
    get_saved_articles,
    delete_article,
    clear_saved_articles,
    save_search,
    get_search_history,
    clear_search_history,
    save_summary,
    get_summary,
)

from news_manager import fetch_all_news
from article_extractor import extract_article_text
from summarizer import summarize_article


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="PULSE | AI NEWS MONITOR",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded",
)

render_logo()
create_database()


# =========================================================
# 2. CUSTOM CSS
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=Space+Mono:wght@400;700&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 5% 0%, rgba(0, 210, 255, .12), transparent 32%),
        radial-gradient(ellipse at 95% 5%, rgba(112, 75, 255, .12), transparent 35%),
        linear-gradient(135deg, #070c16, #0b1424 55%, #080e1b);
    color: #e8f1ff;
    font-family: 'Inter', sans-serif;
}

header[data-testid="stHeader"] {
    background: rgba(7, 12, 22, .65);
}

.block-container {
    max-width: 1500px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101b30, #080f1e);
    border-right: 1px solid rgba(56, 217, 255, .22);
}

section[data-testid="stSidebar"] > div {
    padding-top: 2rem;
}

.sidebar-heading {
    font-family: 'Space Mono', monospace;
    color: #48e5c2;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2.5px;
}

h1, h2, h3 {
    color: #f1f7ff !important;
    letter-spacing: -.5px;
}

h1 {
    font-weight: 900 !important;
}

.section-heading {
    color: #eaf5ff;
    font-size: 19px;
    font-weight: 800;
    letter-spacing: .5px;
    margin-top: 25px;
    margin-bottom: 12px;
}

.section-subtitle {
    color: #7e94b2;
    font-family: 'Space Mono', monospace;
    font-size: 10px;
    letter-spacing: 1.5px;
}

hr {
    border-color: rgba(89, 139, 183, .20) !important;
}

.stButton > button,
.stDownloadButton > button,
.stLinkButton > a {
    border-radius: 9px;
    font-weight: 700;
    transition: all .2s ease;
}

.stButton > button {
    background: linear-gradient(100deg, #06b6d4, #5865f2);
    color: white;
    border: 1px solid rgba(72, 229, 194, .25);
    min-height: 42px;
}

.stButton > button:hover {
    background: linear-gradient(100deg, #16cce8, #7868ff);
    color: white;
    border-color: #48e5c2;
    box-shadow: 0 0 18px rgba(0, 195, 255, .25);
    transform: translateY(-1px);
}

.stButton > button:disabled {
    background: #17243a;
    color: #8495aa;
    border-color: #293b54;
}

.stDownloadButton > button {
    background: #14243a;
    color: #48e5c2;
    border: 1px solid rgba(72, 229, 194, .4);
}

.stDownloadButton > button:hover {
    background: #1a3049;
    color: white;
    border-color: #48e5c2;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, rgba(20, 37, 61, .95), rgba(12, 24, 42, .95));
    border: 1px solid rgba(64, 190, 225, .22);
    border-radius: 13px;
    padding: 17px 18px;
    box-shadow: 0 5px 20px rgba(0, 0, 0, .14);
}

div[data-testid="stMetricLabel"] {
    color: #9aafc9;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
}

div[data-testid="stMetricValue"] {
    color: #48e5c2;
    font-weight: 800;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(145deg, rgba(18, 31, 51, .96), rgba(12, 22, 38, .96));
    border: 1px solid rgba(91, 137, 183, .23);
    border-radius: 13px;
    box-shadow: 0 5px 20px rgba(0, 0, 0, .13);
    transition: border-color .2s ease, box-shadow .2s ease;
}

div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    border-color: rgba(72, 229, 194, .42);
    box-shadow: 0 5px 24px rgba(0, 170, 220, .08);
}

div[data-testid="stExpander"] {
    background: rgba(10, 20, 36, .65);
    border: 1px solid rgba(72, 145, 190, .22);
    border-radius: 10px;
}

div[data-testid="stExpander"] summary {
    color: #48e5c2;
    font-weight: 700;
    letter-spacing: .5px;
}

.stTextInput input,
.stTextArea textarea {
    background: #111f33;
    color: #edf6ff;
    border: 1px solid #304762;
    border-radius: 9px;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: #48e5c2;
    box-shadow: 0 0 0 1px #48e5c2;
}

.stSelectbox div[data-baseweb="select"] {
    background: #111f33;
    border-radius: 9px;
}

.stSlider [data-baseweb="slider"] {
    color: #48e5c2;
}

.stCaption, small {
    color: #91a5bf !important;
}

.stMarkdown p {
    line-height: 1.65;
}

div[data-testid="stDataFrame"] {
    border: 1px solid rgba(72, 145, 190, .22);
    border-radius: 10px;
    overflow: hidden;
}

div[data-testid="stAlert"] {
    border-radius: 10px;
}

a {
    color: #48dff0 !important;
}

footer {
    visibility: hidden;
}

@media (max-width: 768px) {
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .section-heading {
        font-size: 16px;
    }
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. SESSION STATE
# =========================================================

defaults = {
    "articles": [],
    "total_results": 0,
    "last_topic": "",
    "last_search_time": None,
    "search_topic": "",
    "run_history_search": False,
    "selected_date_range": "Last 7 days",
    "pending_topic": None,
    "pending_date_range": None,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# Restore a search selected from Search History.
# This must happen BEFORE creating the sidebar widgets.

if st.session_state.pending_topic is not None:

    st.session_state.search_topic = (
        st.session_state.pending_topic
    )

    if st.session_state.pending_date_range is not None:
        st.session_state.selected_date_range = (
            st.session_state.pending_date_range
        )

    st.session_state.pending_topic = None
    st.session_state.pending_date_range = None

    st.session_state.run_history_search = True


st.session_state.saved_articles = get_saved_articles()


# =========================================================
# 4. SIDEBAR / SEARCH PARAMETERS
# =========================================================

with st.sidebar:

    st.markdown(
        '<div class="sidebar-heading">NEXUS / CONTROL PANEL</div>',
        unsafe_allow_html=True,
    )

    st.markdown("---")

    st.markdown("### SEARCH PARAMETERS")

    topic_input = st.text_input(
        "Search topic(s)",
        placeholder="e.g. Artificial Intelligence, LLMs, Computer Vision",
        key="search_topic",
        help="Enter one topic or multiple topics separated by commas.",
    )

    st.caption(
        "For multiple topics, separate them with commas."
    )

    date_options = [
        "Last 7 days",
        "Last 30 days",
        "Last 90 days",
        "All time",
    ]

    date_range = st.selectbox(
        "TIME RANGE",
        date_options,
        key="selected_date_range",
    )

    article_limit = st.slider(
        "MAX ARTICLES PER TOPIC",
        min_value=5,
        max_value=50,
        value=10,
        step=5,
        help="The limit applies separately to each topic.",
    )

    sort_option = st.selectbox(
        "SORT RESULTS",
        ["Newest first", "Oldest first", "Most points"],
    )

    st.markdown("---")

    search_button = st.button(
        "INITIALIZE SEARCH",
        use_container_width=True,
    )

    st.markdown("---")

    st.markdown(
        '<div class="sidebar-heading">SYSTEM INFORMATION</div>',
        unsafe_allow_html=True,
    )

    st.caption("DATA SOURCES")

    st.write("""
    - Hacker News
    - BBC Technology
    - TechCrunch
    - MIT Technology Review
    - Ars Technica
    """)

    st.caption("APPLICATION")
    st.write("PULSE / AI NEWS MONITOR")

    st.caption("SYSTEM STATUS")
    st.write("● READY")


# =========================================================
# 5. SEARCH EXECUTION  [IMPORTANT FIX]
# =========================================================

# If the user selected a previous search from history,
# trigger the same search process as the search button.

if st.session_state.run_history_search:
    search_button = True
    st.session_state.run_history_search = False


# Execute the search when the button is clicked.

if search_button:

    topics = [
        item.strip()
        for item in topic_input.split(",")
        if item.strip()
    ]

    # Remove duplicate topics.
    topics = list(dict.fromkeys(topics))

    if not topics:

        st.warning(
            "Please enter at least one search topic."
        )

    else:

        try:

            with st.spinner(
                "Searching Hacker News and technology news sources..."
            ):

                articles, total_results = fetch_all_news(
                    topics,
                    date_range,
                    article_limit,
                )

                st.session_state.articles = articles

                st.session_state.total_results = total_results

                st.session_state.last_topic = ", ".join(topics)

                st.session_state.last_search_time = (
                    datetime.now(timezone.utc)
                )

                save_search(
                    ", ".join(topics),
                    date_range,
                )

            st.success(
                f"Search completed! Found {len(articles)} unique articles."
            )

        except Exception as error:

            st.error(
                f"Search failed: {error}"
            )


# =========================================================
# 6. PULSE DASHBOARD HEADER
# =========================================================

st.markdown("""
<style>
.pulse-header {
    background: linear-gradient(110deg, #10243a, #11172d 65%, #192044);
    border: 1px solid rgba(72, 229, 194, .28);
    border-radius: 16px;
    padding: 25px 28px;
    margin: 10px 0 22px 0;
    box-shadow: 0 8px 30px rgba(0, 0, 0, .18);
}
.pulse-eyebrow {
    color: #48e5c2;
    font-family: 'Space Mono', monospace;
    font-size: 10px;
    letter-spacing: 3px;
    margin-bottom: 9px;
}
.pulse-title {
    color: #f1f7ff;
    font-size: 27px;
    font-weight: 800;
    letter-spacing: 1px;
}
.pulse-description {
    color: #9aafc9;
    font-size: 13px;
    margin-top: 8px;
}
.pulse-status {
    display: inline-block;
    color: #48e5c2;
    background: rgba(72, 229, 194, .09);
    border: 1px solid rgba(72, 229, 194, .3);
    border-radius: 20px;
    padding: 6px 12px;
    font-family: 'Space Mono', monospace;
    font-size: 10px;
    letter-spacing: 1px;
    margin-top: 14px;
}
</style>

<div class="pulse-header">
    <div class="pulse-eyebrow">PULSE / INTELLIGENCE TERMINAL / 01</div>
    <div class="pulse-title">Your AI Intelligence Dashboard</div>
    <div class="pulse-description">
        Monitor emerging technologies, AI research, industry developments,
        and global technology discussions from multiple sources.
    </div>
    <div class="pulse-status">
        ● SYSTEM ONLINE &nbsp; | &nbsp; MULTI-SOURCE MONITORING
    </div>
</div>
""", unsafe_allow_html=True)


# =========================================================
# 7. CURRENT DATA AND SOURCE BREAKDOWN
# =========================================================

articles = st.session_state.articles

if articles:

    source_counts = (
        pd.DataFrame(articles)["Source"]
        .fillna("Unknown")
        .value_counts()
    )

else:

    source_counts = pd.Series(dtype="int64")


st.markdown("---")

st.markdown(
    '<div class="section-heading">SOURCE BREAKDOWN</div>',
    unsafe_allow_html=True,
)

if not source_counts.empty:

    source_columns = st.columns(len(source_counts))

    for column, (source_name, article_count) in zip(
        source_columns,
        source_counts.items(),
    ):

        column.metric(
            label=source_name,
            value=int(article_count),
        )

else:

    st.info(
        "No source data available. Initialize a search to see the breakdown."
    )


total_points = sum(
    int(article.get("Points") or 0)
    for article in articles
)

average_points = (
    round(total_points / len(articles), 1)
    if articles else 0
)


st.markdown(
    '<div class="section-heading">SYSTEM ANALYTICS</div>',
    unsafe_allow_html=True,
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "HN MATCHING STORIES",
    f"{st.session_state.total_results:,}",
)

col2.metric(
    "UNIQUE ARTICLES",
    len(articles),
)

col3.metric(
    "TOTAL POINTS",
    f"{total_points:,}",
)

col4.metric(
    "AVG. POINTS",
    average_points,
)


# =========================================================
# 8. TRENDING KEYWORDS
# =========================================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">TRENDING KEYWORDS</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="section-subtitle">'
    'MOST FREQUENT TERMS IN YOUR RETRIEVED ARTICLE TITLES'
    '</div>',
    unsafe_allow_html=True,
)


if articles:

    keyword_results = get_trending_keywords(
        articles,
        top_n=10,
    )

    all_words = {
        word
        for article in articles
        for word in article.get("Title", "").lower().split()
    }

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "UNIQUE TITLE WORDS",
        len(all_words),
    )

    col2.metric(
        "TOP KEYWORDS FOUND",
        len(keyword_results),
    )

    col3.metric(
        "TOP KEYWORD FREQUENCIES",
        sum(count for _, count in keyword_results),
    )

    if keyword_results:

        keyword_df = pd.DataFrame(
            keyword_results,
            columns=["Keyword", "Frequency"],
        ).sort_values(
            "Frequency",
            ascending=True,
        )

        left, right = st.columns([3, 2])

        with left:

            fig_keywords = px.bar(
                keyword_df,
                x="Frequency",
                y="Keyword",
                orientation="h",
                text="Frequency",
                title="Most frequently occurring keywords",
            )

            fig_keywords.update_traces(
                textposition="outside",
            )

            fig_keywords.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#dce7f5",
                yaxis_title="",
                xaxis_title="Occurrences in titles",
            )

            st.plotly_chart(
                fig_keywords,
                use_container_width=True,
            )

        with right:

            st.markdown("#### KEYWORD TABLE")

            display_df = keyword_df.sort_values(
                "Frequency",
                ascending=False,
            ).reset_index(drop=True)

            display_df.index += 1

            st.dataframe(
                display_df,
                use_container_width=True,
            )

        st.caption(
            "These are frequent terms in the retrieved titles, "
            "not a measurement of global internet trends."
        )

    else:

        st.info(
            "Not enough meaningful keywords were found."
        )

else:

    st.info(
        "Perform a search to generate keyword intelligence."
    )


# =========================================================
# 9. ARTICLE CHARTS
# =========================================================

if articles:

    st.markdown("---")

    st.subheader(
        "INTERACTIVE DATA VISUALIZATION"
    )

    chart_df = pd.DataFrame(articles)

    chart_df["Created At"] = pd.to_datetime(
        chart_df["Created At"],
        errors="coerce",
        utc=True,
    )

    chart_df["Points"] = pd.to_numeric(
        chart_df["Points"],
        errors="coerce",
    ).fillna(0)

    chart_df = chart_df.dropna(
        subset=["Created At"]
    )

    if not chart_df.empty:

        chart_df["Date"] = (
            chart_df["Created At"].dt.date.astype(str)
        )

        daily_activity = (
            chart_df.groupby("Date")
            .size()
            .reset_index(name="Articles")
        )

        top_articles = (
            chart_df.nlargest(10, "Points")
            .sort_values("Points", ascending=True)
        )

        left, right = st.columns(2)

        with left:

            st.markdown(
                "#### ARTICLE ACTIVITY"
            )

            fig_activity = px.line(
                daily_activity,
                x="Date",
                y="Articles",
                markers=True,
                title="Articles published per day",
            )

            fig_activity.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#dce7f5",
            )

            st.plotly_chart(
                fig_activity,
                use_container_width=True,
            )

        with right:

            st.markdown(
                "#### TOP DISCUSSIONS"
            )

            fig_points = px.bar(
                top_articles,
                x="Points",
                y="Title",
                orientation="h",
                title="Most popular articles",
                hover_data=["Author", "Search Topic"],
            )

            fig_points.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#dce7f5",
                yaxis_title="",
            )

            st.plotly_chart(
                fig_points,
                use_container_width=True,
            )

    else:

        st.info(
            "No valid dates available for visualization."
        )


# =========================================================
# 10. CURRENT SEARCH INFORMATION
# =========================================================

if st.session_state.last_topic:

    st.markdown("---")

    left, right = st.columns(2)

    with left:

        st.caption(
            "CURRENT SEARCH TOPICS"
        )

        st.markdown(
            f"**{html.escape(st.session_state.last_topic)}**"
        )

    with right:

        st.caption(
            "LAST SEARCH TIME"
        )

        if st.session_state.last_search_time:

            st.write(
                st.session_state.last_search_time.strftime(
                    "%Y-%m-%d %H:%M UTC"
                )
            )


# =========================================================
# 11. INTELLIGENCE FEED
# =========================================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">INTELLIGENCE FEED</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="section-subtitle">'
    'DISCOVER AND EXPLORE TECHNOLOGY DISCUSSIONS'
    '</div>',
    unsafe_allow_html=True,
)


if articles:

    df = pd.DataFrame(articles)

    df["Points"] = pd.to_numeric(
        df["Points"],
        errors="coerce",
    ).fillna(0)

    df["Created At"] = pd.to_datetime(
        df["Created At"],
        errors="coerce",
        utc=True,
    )

    if sort_option == "Newest first":

        df = df.sort_values(
            "Created At",
            ascending=False,
            na_position="last",
        )

    elif sort_option == "Oldest first":

        df = df.sort_values(
            "Created At",
            ascending=True,
            na_position="last",
        )

    else:

        df = df.sort_values(
            "Points",
            ascending=False,
        )


    for index, article in enumerate(
        df.to_dict("records"),
        start=1,
    ):

        title = html.escape(
            str(article.get("Title", "Untitled"))
        )

        author = html.escape(
            str(article.get("Author", "Unknown"))
        )

        source = html.escape(
            str(article.get("Source", "Unknown"))
        )

        topic = html.escape(
            str(article.get("Search Topic", "Unknown"))
        )

        points = int(
            article.get("Points") or 0
        )

        created_at = article.get("Created At")

        created_at = (
            created_at.strftime("%Y-%m-%d %H:%M UTC")
            if pd.notna(created_at)
            else "Date unavailable"
        )

        url = str(
            article.get("URL", "") or ""
        )

        parsed_url = urlparse(url)

        valid_url = (
            parsed_url.scheme in ("http", "https")
            and bool(parsed_url.netloc)
        )

        article_id = str(
            article.get("Object_ID")
            or article.get("URL")
            or f"article_{index}"
        )

        with st.container(border=True):

            col1, col2, col3 = st.columns([5, 1, 1])

            with col1:

                st.markdown(
                    f"**{index:02d} / {title}**"
                )

                st.caption(
                    f"SOURCE: {source} | "
                    f"TOPIC: {topic} | "
                    f"AUTHOR: {author} | "
                    f"POINTS: {points} | "
                    f"DATE: {created_at}"
                )

            with col2:

                if valid_url:

                    st.link_button(
                        "OPEN STORY",
                        url,
                        use_container_width=True,
                    )

                else:

                    st.caption(
                        "Link unavailable"
                    )

            with col3:

                if article_id in st.session_state.saved_articles:

                    st.button(
                        "SAVED ✓",
                        key=f"saved_{article_id}",
                        disabled=True,
                        use_container_width=True,
                    )

                else:

                    if st.button(
                        "BOOKMARK",
                        key=f"bookmark_{article_id}",
                        use_container_width=True,
                    ):

                        save_article(
                            article_id,
                            article,
                        )

                        st.session_state.saved_articles = (
                            get_saved_articles()
                        )

                        st.toast(
                            "Article saved permanently!"
                        )

                        st.rerun()


            # -------------------------------------------------
            # AI ARTICLE SUMMARY
            # -------------------------------------------------

            with st.expander(
                "AI ARTICLE SUMMARY",
                expanded=False,
            ):

                saved_summary = get_summary(article_id)

                if saved_summary:

                    st.caption(
                        f"SUMMARY BASIS: "
                        f"{saved_summary.get('summary_basis', 'Unknown')}"
                    )

                    st.markdown("**SUMMARY**")

                    st.write(
                        saved_summary.get("summary", "")
                    )

                    st.markdown("**KEY POINTS**")

                    for point in saved_summary.get("key_points", []):
                        st.markdown(f"- {point}")

                    st.markdown("**WHY IT MATTERS**")

                    st.write(
                        saved_summary.get("why_it_matters", "")
                    )

                    summary_topics = saved_summary.get("topics", [])

                    if summary_topics:

                        st.markdown(
                            "**TOPICS:** " + " · ".join(summary_topics)
                        )

                    st.caption(
                        "Generated and saved: "
                        + str(saved_summary.get("generated_at", "Unknown"))
                    )

                    if st.button(
                        "REGENERATE SUMMARY",
                        key=f"regenerate_summary_{article_id}",
                        use_container_width=True,
                    ):

                        try:

                            with st.spinner(
                                "Extracting article and generating a new Gemini summary..."
                            ):

                                article_text = (
                                    extract_article_text(url)
                                    if valid_url else None
                                )

                                result = summarize_article(
                                    article,
                                    article_text=article_text,
                                )

                                save_summary(
                                    article_id,
                                    result,
                                )

                            st.success(
                                "Summary regenerated and saved."
                            )

                            st.rerun()

                        except Exception as error:

                            st.error(
                                f"Could not regenerate summary: {error}"
                            )

                else:

                    st.caption(
                        "Generate an evidence-based summary of this article using Gemini."
                    )

                    if st.button(
                        "GENERATE AI SUMMARY",
                        key=f"generate_summary_{article_id}",
                        use_container_width=True,
                        disabled=not valid_url,
                    ):

                        try:

                            with st.spinner(
                                "Extracting article text and asking Gemini to summarize..."
                            ):

                                article_text = extract_article_text(url)

                                result = summarize_article(
                                    article,
                                    article_text=article_text,
                                )

                                save_summary(
                                    article_id,
                                    result,
                                )

                            st.success(
                                "AI summary generated and saved."
                            )

                            st.rerun()

                        except Exception as error:

                            st.error(
                                f"Could not generate summary: {error}"
                            )

                    if not valid_url:

                        st.info(
                            "A valid article URL is not available, "
                            "so a summary cannot be generated."
                        )


    # -----------------------------------------------------
    # CSV EXPORT
    # -----------------------------------------------------

    export_df = df.copy()

    export_df["Created At"] = (
        export_df["Created At"].astype(str)
    )

    csv_data = export_df.to_csv(
        index=False
    ).encode("utf-8")

    st.markdown("---")

    st.download_button(
        label="DOWNLOAD SEARCH RESULTS (CSV)",
        data=csv_data,
        file_name="ai_news_results.csv",
        mime="text/csv",
        use_container_width=True,
    )

else:

    st.info(
        "No articles available. Enter one or more topics "
        "in the control panel and initialize a search."
    )


# =========================================================
# 12. SAVED ARTICLES
# =========================================================

st.markdown("---")

st.subheader(
    "SAVED ARTICLES"
)

st.caption(
    "YOUR PERSONAL COLLECTION OF BOOKMARKED ARTICLES"
)

saved_articles = get_saved_articles()

st.session_state.saved_articles = saved_articles

st.metric(
    "BOOKMARKED ARTICLES",
    len(saved_articles),
)


if saved_articles:

    for article_id, article in list(saved_articles.items()):

        title = html.escape(
            str(article.get("Title", "Untitled"))
        )

        author = html.escape(
            str(article.get("Author", "Unknown"))
        )

        source = html.escape(
            str(article.get("Source", "Unknown"))
        )

        points = int(
            article.get("Points") or 0
        )

        created_at = html.escape(
            str(article.get("Created At", "Date unavailable"))
        )

        url = str(
            article.get("URL", "") or ""
        )

        parsed_url = urlparse(url)

        valid_url = (
            parsed_url.scheme in ("http", "https")
            and bool(parsed_url.netloc)
        )

        with st.container(border=True):

            col1, col2, col3 = st.columns([5, 1, 1])

            with col1:

                st.markdown(
                    f"**{title}**"
                )

                st.caption(
                    f"SOURCE: {source} | "
                    f"AUTHOR: {author} | "
                    f"POINTS: {points} | "
                    f"DATE: {created_at}"
                )

            with col2:

                if valid_url:

                    st.link_button(
                        "OPEN STORY",
                        url,
                        use_container_width=True,
                    )

            with col3:

                if st.button(
                    "REMOVE",
                    key=f"remove_{article_id}",
                    use_container_width=True,
                ):

                    delete_article(article_id)

                    st.session_state.saved_articles = (
                        get_saved_articles()
                    )

                    st.toast(
                        "Article removed from database."
                    )

                    st.rerun()


    if st.button(
        "CLEAR ALL SAVED ARTICLES"
    ):

        clear_saved_articles()

        st.session_state.saved_articles = (
            get_saved_articles()
        )

        st.toast(
            "All saved articles deleted."
        )

        st.rerun()

else:

    st.info(
        "No saved articles yet. Use the BOOKMARK button "
        "in the Intelligence Feed to save articles."
    )


# =========================================================
# 13. SEARCH HISTORY
# =========================================================

st.markdown("---")

st.subheader(
    "SEARCH HISTORY"
)

st.caption(
    "YOUR PREVIOUS SEARCHES — PERMANENTLY STORED"
)

search_history = get_search_history()


if search_history:

    st.metric(
        "TOTAL RECENT SEARCHES",
        len(search_history),
    )

    for index, search in enumerate(search_history):

        col1, col2, col3 = st.columns([3, 2, 1])

        with col1:

            st.write(
                f"🔎 {search['Topic']}"
            )

        with col2:

            st.caption(
                f"{search['Date Range']} | "
                f"{search['Searched At']}"
            )

        with col3:

            if st.button(
                "SEARCH AGAIN",
                key=f"history_{index}",
            ):

                st.session_state.pending_topic = (
                    search["Topic"]
                )

                st.session_state.pending_date_range = (
                    search["Date Range"]
                )

                st.rerun()


    st.markdown("---")

    if st.button(
        "CLEAR SEARCH HISTORY",
        use_container_width=True,
    ):

        clear_search_history()

        st.toast(
            "Search history cleared successfully!"
        )

        st.rerun()

else:

    st.info(
        "No search history available. "
        "Your searches will automatically appear here."
    )


# =========================================================
# 14. ABOUT PULSE
# =========================================================

st.markdown("---")

with st.expander("ABOUT PULSE | PROJECT INFORMATION"):

    st.markdown("### PULSE — AI News Monitor")

    st.write(
        "PULSE is a multi-source AI-powered news monitoring "
        "application designed to help users discover, explore, "
        "and understand emerging developments in artificial "
        "intelligence and technology."
    )

    st.markdown("#### Key Capabilities")

    st.markdown("""
    - Multi-source technology news aggregation
    - Topic-based news discovery and date filtering
    - AI-powered article summarization using Google Gemini
    - Automatic extraction of article content
    - Article bookmarking and search history
    - Trending keyword analysis and interactive visualizations
    - CSV export of search results
    """)

    st.markdown("#### Technology Stack")

    st.write(
        "Python · Streamlit · Pandas · Plotly · Google Gemini API "
        "· Hacker News API · RSS Feeds · SQLite"
    )

    st.markdown("#### Developer")

    st.write("Muhammad Haseeb Khan")

    st.caption(
        "AI/ML Engineer | Educator | Project Developer"
    )

    st.markdown(
        "[LinkedIn](https://www.linkedin.com/in/"
        "muhammad-haseeb-khan-8a13473a6/) · "
        "[GitHub](https://github.com/engrmhaseeb)"
    )



# =========================================================
# 15. PROFESSIONAL FOOTER
# =========================================================

st.markdown("---")

st.html("""
<div style="
    background: linear-gradient(110deg, #10243a, #11172d);
    border: 1px solid rgba(72, 229, 194, 0.30);
    border-radius: 14px;
    padding: 30px 20px;
    margin-top: 15px;
    text-align: center;
    font-family: Inter, sans-serif;
">

    <div style="
        color: #48e5c2;
        font-family: monospace;
        font-size: 12px;
        font-weight: bold;
        letter-spacing: 4px;
        margin-bottom: 20px;
    ">
        PULSE | AI NEWS MONITOR
    </div>

    <div style="
        color: #f1f7ff;
        font-size: 19px;
        font-weight: 700;
        margin-bottom: 7px;
    ">
        Muhammad Haseeb Khan
    </div>

    <div style="
        color: #9aafc9;
        font-size: 13px;
        margin-bottom: 20px;
    ">
        AI/ML Engineer | Educator
    </div>

    <div style="
        color: #48e5c2;
        font-size: 12px;
        margin-bottom: 15px;
    ">
        Designed & Developed by
    </div>

    <div style="
        font-size: 13px;
        margin-bottom: 22px;
    ">
        <a href="https://www.linkedin.com/in/muhammad-haseeb-khan-8a13473a6/"
           target="_blank"
           style="color: #48e5c2; text-decoration: none; margin: 0 12px;">
            LinkedIn
        </a>

        <a href="https://github.com/engrmhaseeb"
           target="_blank"
           style="color: #48e5c2; text-decoration: none; margin: 0 12px;">
            GitHub
        </a>

        <a href="https://pulse-ai-news-monitor.streamlit.app/"
           target="_blank"
           style="color: #48e5c2; text-decoration: none; margin: 0 12px;">
            Live Demo
        </a>
    </div>

    <div style="
        border-top: 1px solid rgba(89, 139, 183, 0.20);
        padding-top: 17px;
        color: #7187a3;
        font-family: monospace;
        font-size: 10px;
        letter-spacing: 1.5px;
    ">
        BUILT WITH PYTHON | STREAMLIT | GOOGLE GEMINI
    </div>

</div>
""")
