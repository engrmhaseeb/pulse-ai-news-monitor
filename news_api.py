import time
import requests

API_URL = "https://hn.algolia.com/api/v1/search"


def get_date_filter(selected_range):
    """Convert the selected date range into an Algolia numeric filter."""

    days_mapping = {
        "Last 7 days": 7,
        "Last 30 days": 30,
        "Last 90 days": 90,
    }

    if selected_range == "All time":
        return None

    if selected_range not in days_mapping:
        raise ValueError(f"Unsupported date range: {selected_range}")

    cutoff_time = int(time.time()) - (
        days_mapping[selected_range] * 24 * 60 * 60
    )

    return f"created_at_i>{cutoff_time}"


def fetch_news(search_topic, selected_range, limit):
    """Fetch stories for one search topic."""

    parameters = {
        "query": search_topic,
        "tags": "story",
        "hitsPerPage": limit,
    }

    date_filter = get_date_filter(selected_range)
    if date_filter:
        parameters["numericFilters"] = date_filter

    response = requests.get(
        API_URL,
        params=parameters,
        timeout=25,
    )
    response.raise_for_status()

    data = response.json()
    if not isinstance(data, dict):
        raise ValueError("Unexpected API response format.")

    hits = data.get("hits", [])
    if not isinstance(hits, list):
        raise ValueError("Article data is not in the expected format.")

    articles = []

    for item in hits:
        if not isinstance(item, dict):
            continue

        title = (
            item.get("title")
            or item.get("story_title")
            or "Untitled"
        )
        object_id = str(item.get("objectID") or "")

        url = (
            item.get("url")
            or item.get("story_url")
            or ""
        )

        if not url and object_id:
            url = f"https://news.ycombinator.com/item?id={object_id}"

        articles.append({
            "Title": title,
            "Author": item.get("author") or "Unknown",
            "URL": url,
            "Points": item.get("points") or 0,
            "Created At": item.get("created_at") or "",
            "Object_ID": object_id,
            "Search Topic": search_topic,
        })

    total_results = data.get("nbHits", len(articles))
    return articles, total_results


def fetch_multiple_topics(topics, selected_range, limit):
    """
    Search topics one by one, combine the returned stories,
    and remove duplicate stories using their Algolia object ID.
    """

    combined_articles = []
    total_results = 0
    seen_ids = set()
    seen_urls = set()

    for topic in topics:
        articles, topic_total = fetch_news(
            topic,
            selected_range,
            limit,
        )
        total_results += int(topic_total or 0)

        for article in articles:
            object_id = article.get("Object_ID", "")
            url = article.get("URL", "")

            if object_id and object_id in seen_ids:
                continue

            if not object_id and url and url in seen_urls:
                continue

            if object_id:
                seen_ids.add(object_id)
            if url:
                seen_urls.add(url)

            combined_articles.append(article)

    # Sort combined results newest-first by their timestamp string.
    combined_articles.sort(
        key=lambda item: item.get("Created At", ""),
        reverse=True,
    )

    return combined_articles, total_results
