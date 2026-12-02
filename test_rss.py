
from rss_api import RSS_SOURCES, fetch_rss_news

search_topic = "AI"

for source_name, feed_url in RSS_SOURCES.items():

    print("\n" + "=" * 60)
    print("SOURCE:", source_name)
    print("=" * 60)

    try:
        articles = fetch_rss_news(
            source_name=source_name,
            feed_url=feed_url,
            search_topic=search_topic,
            limit=5
        )

        print("Articles found:", len(articles))

        for article in articles:
            print("\nTitle:", article["Title"])
            print("URL:", article["URL"])

    except Exception as error:
        print("Error:", error)
