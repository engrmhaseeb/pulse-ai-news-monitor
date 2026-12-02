# PULSE — AI News Monitor

![PULSE AI News Monitor](pulse_logo.png)

**Signal Over Noise.**

PULSE is an AI-powered news monitoring dashboard built with Python and Streamlit. It collects technology and AI-related news from multiple sources, extracts article content, and uses Google Gemini to generate structured summaries.

## Features

- **Multi-source news aggregation:** Collects articles from Hacker News, BBC Technology, TechCrunch, MIT Technology Review, and Ars Technica.
- **Multi-topic search:** Search multiple topics simultaneously.
- **Date filtering:** Filter articles by recent time periods.
- **AI-powered summaries:** Generate article summaries using Google Gemini.
- **Full article extraction:** Extracts readable article content using Trafilatura when available.
- **Structured summaries:** Includes summary, key points, why it matters, and topics.
- **Summary caching:** Stores generated summaries in SQLite to reduce repeated API calls.
- **Bookmarks:** Save articles for later reading.
- **Search history:** Revisit previous searches.
- **Analytics:** Explore frequently occurring keywords and source distributions.
- **CSV export:** Export collected news articles.
- **Custom dashboard:** A dark-themed Streamlit interface with PULSE branding.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive dashboard |
| Google Gemini | AI article summarization |
| Hacker News Algolia API | News retrieval |
| RSS feeds | Additional news sources |
| Trafilatura | Article text extraction |
| SQLite | Local database |
| Pandas | Data processing |
| Plotly | Data visualization |
| Requests | HTTP requests |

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
├── pulse_logo.png
│
├── requirements.txt
├── README.md
├── .gitignore
└── .env.example
```

The application creates `news_monitor.db` automatically when it runs.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/engrmhaseeb/pulse-ai-news-monitor.git
```

### 2. Navigate into the project

```bash
cd pulse-ai-news-monitor
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Gemini API Configuration

PULSE uses Google Gemini for AI-powered article summarization.

1. Obtain a Gemini API key through Google AI Studio.
2. Create a `.env` file in the project root.
3. Add your API key:

```env
GEMINI_API_KEY=your_api_key_here
```

**Security:** Never commit your actual `.env` file or expose your API key publicly.

## Run the Application

Start the Streamlit dashboard:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## How to Use

1. Open the PULSE dashboard.
2. Enter one or more topics in the search field
