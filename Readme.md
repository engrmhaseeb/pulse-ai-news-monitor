
<div align="center">

# PULSE — AI News Monitor

### Signal Over Noise.

**An AI-powered technology news monitoring and summarization dashboard.**

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Open%20PULSE-00C9A7?style=for-the-badge)](https://pulse-ai-news-monitor.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.11-blue?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Framework-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Google Gemini](https://img.shields.io/badge/AI-Google%20Gemini-8E75B2?style=flat-square)](https://ai.google.dev/)

</div>

---


![PULSE AI News Monitor](pulse_logo.png)



## Overview

PULSE brings technology and AI-related news from multiple sources into one dashboard. It retrieves articles, extracts readable content, and uses Google Gemini to generate structured AI-powered summaries.

The goal is simple: **spend less time searching and more time understanding what matters.**

</div>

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
