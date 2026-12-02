
from rss_api import RSS_SOURCES, fetch_rss_news
from article_extractor import extract_article_text
from summarizer import summarize_article


source_name = "BBC Technology"
feed_url = RSS_SOURCES[source_name]

print("Fetching BBC articles...")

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

    print("\nARTICLE:", article["Title"])

    print("\nExtracting full article...")
    article_text = extract_article_text(article["URL"])

    if article_text:
        print("Full article extracted!")
        print("Characters:", len(article_text))
    else:
        print("Extraction failed. Using RSS description.")

    print("\nGenerating Gemini summary...")

    result = summarize_article(
        article,
        article_text=article_text
    )

    print("\n" + "=" * 60)
    print("AI NEWS INTELLIGENCE")
    print("=" * 60)

    print("\nTITLE:")
    print(result["title"])

    print("\nSUMMARY:")
    print(result["summary"])

    print("\nKEY POINTS:")
    for point in result["key_points"]:
        print("-", point)

    print("\nWHY IT MATTERS:")
    print(result["why_it_matters"])

    print("\nTOPICS:")
    for topic in result["topics"]:
        print("-", topic)

    print("\nSUMMARY BASIS:")
    print(result["summary_basis"])

    print("\n" + "=" * 60)
