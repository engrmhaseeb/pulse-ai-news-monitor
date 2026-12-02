 <div align="center">

# PULSE — AI News Monitor

### Signal Over Noise.

**An AI-powered technology news monitoring and summarization dashboard.**

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Open%20PULSE-00C9A7?style=for-the-badge)](https://pulse-ai-news-monitor.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.11-blue?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Framework-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Google Gemini](https://img.shields.io/badge/AI-Google%20Gemini-8E75B2?style=flat-square)](https://ai.google.dev/)

</div>

![PULSE AI News Monitor](pulse_logo.png)

---

## Overview

PULSE is an AI-powered technology news monitoring application that brings information from multiple technology news sources into one interactive dashboard.

It collects articles through APIs and RSS feeds, extracts readable article content, and uses Google Gemini to generate structured summaries, key points, and explanations of why an article matters.

The goal is simple: **spend less time searching and more time understanding what matters.**

PULSE combines Python-based API integration, web content extraction, generative AI, data processing, and interactive visualization in a single application.

**Live Application:** https://pulse-ai-news-monitor.streamlit.app/

---

## Application Screenshots

### 1. Main Dashboard

![PULSE Main Dashboard](screenshots/dashboard.JPG)

### 2. About PULSE

![About PULSE](screenshots/About_pulse.JPG)

### 3. AI-Powered Article Summarization

![AI Article Summary](screenshots/ai_article_summary.JPG)

### 4. Article Feed

![PULSE Articles](screenshots/articles.JPG)

### 5. Analytics Dashboard

![PULSE Analytics](screenshots/analyatical_dashboard.JPG)

---

## Features

### 📰 Multi-Source News Aggregation

- Collects technology and AI-related news from multiple sources.
- Integrates Hacker News Algolia API and RSS feeds.
- Supports multiple topic searches.
- Provides date filtering and article sorting.
- Allows users to control the number of retrieved articles.

### 🤖 AI-Powered Article Summarization

- Uses Google Gemini to generate article summaries.
- Extracts important key points.
- Explains why an article matters.
- Identifies relevant topics from article content.
- Uses full article text when available, with RSS descriptions as a fallback.

### 📊 News Analytics

- Visualizes article distribution across news sources.
- Identifies trending keywords and topics.
- Provides insights into retrieved articles.
- Uses interactive data visualizations.

### 🔖 Personal News Management

- Bookmark interesting articles.
- Maintain search history.
- Export article data to CSV.

### ⚡ Performance and Data Management

- Extracts readable article content using Trafilatura.
- Stores generated summaries in SQLite for caching.
- Uses Streamlit caching to improve application responsiveness.

---

## System Architecture

PULSE uses a modular pipeline to collect technology news, process articles, generate AI summaries, and display insights through an interactive dashboard.

### Architecture Diagram

```mermaid
flowchart LR
    A["NEWS SOURCES"] --> B["DATA COLLECTION"]
    B --> C["ARTICLE EXTRACTION"]
    C --> D["GEMINI AI"]
    D --> E["AI SUMMARIES"]
    E --> F["SQLITE DATABASE"]
    E --> G["STREAMLIT APP"]
    F --> G
    G --> H["ANALYTICS & EXPORT"]

    style A fill:#dbeafe,stroke:#2563eb,color:#111827
    style B fill:#dcfce7,stroke:#16a34a,color:#111827
    style C fill:#dcfce7,stroke:#16a34a,color:#111827
    style D fill:#f3e8ff,stroke:#9333ea,color:#111827
    style E fill:#f3e8ff,stroke:#9333ea,color:#111827
    style F fill:#fef3c7,stroke:#d97706,color:#111827
    style G fill:#fef3c7,stroke:#d97706,color:#111827
    style H fill:#fef3c7,stroke:#d97706,color:#111827
```

### Architecture Components

| Component | Technology | Purpose |
|---|---|---|
| News Sources | Hacker News, BBC, TechCrunch, MIT Technology Review, Ars Technica | Collect technology news |
| Data Collection | APIs and RSS | Fetch news articles |
| Article Extraction | Trafilatura | Extract article content |
| AI Engine | Google Gemini API | Generate AI-powered summaries |
| Database | SQLite | Cache summaries, bookmarks, and search history |
| Frontend | Streamlit | Display news and summaries |
| Analytics | Python and Pandas | Analyze news and trends |
| Export | CSV | Download article data |

### Data Processing Workflow

1. Collect news from multiple sources.
2. Extract and clean article content.
3. Generate summaries using Google Gemini.
4. Cache summaries and user data in SQLite.
5. Display articles and summaries in Streamlit.
6. Provide analytics, bookmarks, search history, and CSV export.



### Workflow Explanation

1. **News Collection:** Retrieves articles from Hacker News and technology RSS feeds.
2. **Article Processing:** Extracts readable content from article webpages using Trafilatura.
3. **AI Summarization:** Sends available article content to Google Gemini for summarization.
4. **Structured Output:** Generates summaries, key points, and explanations of article relevance.
5. **Caching:** Stores generated summaries in SQLite to avoid unnecessary repeated processing.
6. **Presentation:** Displays articles, summaries, and analytical information through Streamlit.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Core programming language |
| Streamlit | Interactive web application and dashboard |
| Google Gemini API | AI-powered article summarization |
| Hacker News Algolia API | News search and retrieval |
| RSS / Feedparser | Collecting articles from news feeds |
| Trafilatura | Extracting readable article content |
| SQLite | Local database and summary caching |
| Pandas | Data processing and CSV export |
| Plotly | Interactive data visualizations |
| Requests | HTTP requests and API communication |
| Python-dotenv | Local environment variable management |

### Core Python Libraries

- `google-genai` — Gemini API integration
- `feedparser` — RSS feed parsing
- `trafilatura` — Article content extraction
- `pandas` — Data manipulation
- `plotly` — Interactive charts
- `streamlit` — Dashboard development
- `requests` — HTTP communication
- `python-dotenv` — Environment configuration

---

## Project Structure

```text
pulse-ai-news-monitor/
│
├── app.py
├── analytics.py
├── article_extractor.py
├── database.py
├── logo.py
├── news_api.py
├── news_manager.py
├── rss_api.py
├── summarizer.py
│
├── pulse_logo.png
├── Readme.md
├── requirements.txt
├── .gitignore
│
└── screenshots/
    ├── About_pulse.JPG
    ├── ai_article_summary.JPG
    ├── analyatical_dashboard.JPG
    ├── articles.JPG
    └── dashboard.JPG
```

**Note:** The application creates its SQLite database (`news_monitor.db`) automatically when it runs. The database file contains runtime data and is not required in the GitHub repository.

---

## Installation and Setup

Follow these steps to run PULSE locally.

### 1. Clone the Repository

```bash
git clone https://github.com/engrmhaseeb/pulse-ai-news-monitor.git
cd pulse-ai-news-monitor
```

### 2. Create a Virtual Environment

**Windows:**

```powershell
py -3.11 -m venv .venv
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Gemini API Key

PULSE uses Google Gemini for AI-powered article summarization.

1. Obtain an API key from [Google AI Studio](https://aistudio.google.com/apikey).
2. Create a `.env` file in the project root directory.
3. Add the following configuration:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace `your_gemini_api_key` with your actual API key.

**Security:** Never commit your `.env` file or expose your API key publicly.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

### 6. Cloud Deployment

PULSE is deployed using Streamlit Community Cloud.

[Open PULSE Live Application](https://pulse-ai-news-monitor.streamlit.app/)

For cloud deployment, configure the `GEMINI_API_KEY` in the application's Streamlit Secrets settings:

```toml
GEMINI_API_KEY = "your_gemini_api_key"
```

Do not publish your actual API key in the repository.

---

## How to Use

1. Open the PULSE application.
2. Enter one or more technology or AI-related topics in the search field.
3. Select the available search and date-filtering options.
4. Run the search to retrieve matching articles.
5. Browse articles from the integrated news sources.
6. Open an article to access its AI-powered summary when summarization is available.
7. Review the generated summary, key points, and explanation of why the article matters.
8. Bookmark articles you want to revisit.
9. Explore analytics, source distribution, and trending keywords.
10. Access previous searches through search history.
11. Export article data to CSV when needed.

---

## Security and Configuration

- Store API keys in local environment variables or Streamlit Secrets.
- Keep `.env` out of version control.
- Do not upload personal API keys or credentials.
- Keep local database files and virtual environments out of the public repository.

---

## About the Developer

**Muhammad Haseeb Khan**  
AI/ML Engineer | Educator

I have an academic background in Electrical Engineering and Artificial Intelligence, with interests in machine learning, deep learning, computer vision, and practical AI applications.

PULSE was developed as a hands-on project to explore Python-based API integration, news aggregation, AI-powered text summarization, data processing, database management, and interactive dashboard development.

### Connect with Me

- **LinkedIn:** [Muhammad Haseeb Khan](https://www.linkedin.com/in/muhammad-haseeb-khan-8a13473a6/)
- **GitHub:** [@engrmhaseeb](https://github.com/engrmhaseeb)

---

## Acknowledgements

- [Google Gemini](https://ai.google.dev/) for AI-powered summarization.
- [Streamlit](https://streamlit.io/) for the interactive application framework.
- [Hacker News](https://news.ycombinator.com/) for news search capabilities.
- [BBC Technology](https://www.bbc.com/news/technology), [TechCrunch](https://techcrunch.com/), [MIT Technology Review](https://www.technologyreview.com/), and [Ars Technica](https://arstechnica.com/) for technology news content.

---

<div align="center">

**PULSE — Signal Over Noise.**

Built with Python, Streamlit, and Google Gemini.

</div>
