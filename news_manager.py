
from datetime import datetime, timezone, timedelta

from news_api import fetch_multiple_topics
from rss_api import RSS_SOURCES, fetch_rss_news


def is_within_date_range(article, selected_range):

    days_mapping = {
        "Last 7 days": 7,
        "Last 30 days": 30,
        "Last 90 days": 90,
        "All time": None,
    }

    if selected_range not in days_mapping:
        raise ValueError(f"Unsupported date range: {selected_range}")

    days = days_mapping[selected_range]

    if days is None:
        return True

    created_at = article.get("Created At", "")

    if not created_at:
        return False

    try:
        published_date = datetime.fromisoformat(
            created_at.replace("Z", "+00:00")
        )

        if published_date.tzinfo is None:
            published_date = published_date.replace(
                tzinfo=timezone.utc
            )

        cutoff = datetime.now(timezone.utc) - timedelta(days=days)

        return published_date >= cutoff

    except ValueError:
        return False


def fetch_all_news(topics, selected_range, limit=10):

    all_articles = []

    # 1. Fetch Hacker News articles
    hn_articles, hn_total = fetch_multiple_topics(
        topics,
        selected_range,
        limit
    )

    for article in hn_articles:
        article["Source"] = "Hacker News"

    all_articles.extend(hn_articles)

    # 2. Fetch RSS articles
    for topic in topics:

        for source_name, feed_url in RSS_SOURCES.items():

            try:
                rss_articles = fetch_rss_news(
                    source_name,
                    feed_url,
                    topic,
                    limit
                )

                # Apply date filtering to RSS articles
                filtered_articles = [
                    article for article in rss_articles
                    if is_within_date_range(
                        article,
                        selected_range
                    )
                ]

                all_articles.extend(filtered_articles)

            except Exception as error:
                print(f"{source_name} failed: {error}")

    # 3. Remove duplicate URLs
    unique_articles = []
    seen_urls = set()

    for article in all_articles:

        url = article.get("URL", "").strip()

        if url and url in seen_urls:
            continue

        if url:
            seen_urls.add(url)

        unique_articles.append(article)

    # 4. Sort newest first
    unique_articles.sort(
        key=lambda article: article.get("Created At", ""),
        reverse=True
    )

    return unique_articles, hn_total
