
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

### 📰 Multi-Source News Aggregation
- Collect technology and AI-related news from multiple sources.
- Integrates Hacker News Algolia API and RSS feeds.
- Supports multiple topic searches and date filtering.
- Sort and limit retrieved articles.

### 🤖 AI-Powered Article Summarization
- Uses Google Gemini to generate article summaries.
- Extracts key points and explains why each article matters.
- Identifies relevant topics from article content.
- Uses full article text when available, with RSS descriptions as a fallback.

### 📊 News Analytics
- Visualizes article distribution across news sources.
- Identifies trending keywords and topics.
- Provides insights into retrieved articles.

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

PULSE follows a modular news-processing workflow:

```mermaid
flowchart TD
    A["News Sources<br/>Hacker News, BBC, TechCrunch,<br/>MIT Technology Review, Ars Technica"]
    B["News Collection<br/>API and RSS Integration"]
    C["Article Processing<br/>Trafilatura Extraction"]
    D["AI Summarization<br/>Google Gemini"]
    E["Summary and Key Points"]
    F["SQLite Database<br/>Summary Caching"]
    G["Streamlit Dashboard"]
    H["Analytics, Bookmarks<br/>Search History and CSV Export"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    E --> G
    F --> G
    G --> H
```

## Technology Stack

| Technology | Purpose |
|---|---|
| **Python 3.11** | Core programming language |
| **Streamlit** | Interactive web application and dashboard |
| **Google Gemini API** | AI-powered article summarization |
| **Hacker News Algolia API** | News search and retrieval |
| **RSS / Feedparser** | Collecting articles from technology news feeds |
| **Trafilatura** | Extracting readable article content |
| **SQLite** | Persistent local storage and summary caching |
| **Pandas** | Data processing and CSV export |
| **Plotly** | Interactive data visualizations |
| **Requests** | HTTP requests and API communication |
| **Python-dotenv** | Local environment variable management |

### Core Python Libraries

- `google-genai` — Gemini API integration
- `feedparser` — RSS feed parsing
- `trafilatura` — Article content extraction
- `pandas` — Data manipulation
- `plotly` — Interactive charts
- `streamlit` — Dashboard development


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

PULSE is also deployed on Streamlit Community Cloud.

[Open Live Application](https://pulse-ai-news-monitor.streamlit.app/)

For cloud deployment, configure `GEMINI_API_KEY` in the application's Streamlit Secrets settings.

## How to Use

1. Open the PULSE dashboard.
2. Enter one or more topics in the search field



---

## About the Developer

**Muhammad Haseeb Khan**  
AI/ML Engineer | Educator

I have an academic background in Electrical Engineering and Artificial Intelligence, with interests in machine learning, deep learning, computer vision, and practical AI applications.

PULSE was developed as a hands-on project to explore Python-based API integration, news aggregation, AI-powered text summarization, data processing, and interactive dashboard development.

### Connect with Me

- **LinkedIn:** [Muhammad Haseeb Khan](https://www.linkedin.com/in/muhammad-haseeb-khan-8a13473a6/)
- **GitHub:** [@engrmhaseeb](https://github.com/engrmhaseeb)

---

## Acknowledgements

- [Google Gemini](https://ai.google.dev/) for AI-powered summarization.
- [Streamlit](https://streamlit.io/) for the interactive application framework.
- [Hacker News](https://news.ycombinator.com/) and the integrated technology news sources for news content.
