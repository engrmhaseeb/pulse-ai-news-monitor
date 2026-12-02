
from rss_api import RSS_SOURCES, fetch_rss_news
from article_extractor import extract_article_text


# Fetch one real BBC article
source_name = "BBC Technology"
feed_url = RSS_SOURCES[source_name]

articles = fetch_rss_news(
    source_name=source_name,
    feed_url=feed_url,
    search_topic="AI",
    limit=5
)

if not articles:
    print("No articles found.")

else:
    article = articles[0]

    print("ARTICLE TITLE:")
    print(article["Title"])

    print("\nExtracting full article text...")

    article_text = extract_article_text(article["URL"])

    if article_text:
        print("\nExtraction successful!")
        print("Extracted characters:", len(article_text))

        print("\nARTICLE CONTENT:")
        print(article_text[:3000])

    else:
        print("\nFull article extraction failed.")
        print("We may need to use the RSS description instead.")
