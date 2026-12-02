
import feedparser
from datetime import datetime, timezone

RSS_SOURCES = {
    "BBC Technology": "https://feeds.bbci.co.uk/news/technology/rss.xml",
    "TechCrunch": "https://techcrunch.com/feed/",
    "MIT Technology Review": "https://www.technologyreview.com/feed/",
    "Ars Technica": "https://feeds.arstechnica.com/arstechnica/index",
}


def fetch_rss_news(source_name, feed_url, search_topic, limit=10):

    feed = feedparser.parse(feed_url)

    articles = []

    for item in feed.entries:

        title = item.get("title", "Untitled")
        url = item.get("link", "")
        summary = item.get("summary", "")

        if search_topic.lower() not in (
            title + " " + summary
        ).lower():
            continue

        published = item.get("published_parsed")

        if published:
            created_at = datetime(
                *published[:6],
                tzinfo=timezone.utc
            ).isoformat()
        else:
            created_at = ""

        articles.append({
            "Title": title,
            "Description": summary,
            "Author": item.get("author", source_name),
            "URL": url,
            "Points": 0,
            "Created At": created_at,
            "Object_ID": url or title,
            "Search Topic": search_topic,
            "Source": source_name,
        })

        if len(articles) >= limit:
            break

    return articles
