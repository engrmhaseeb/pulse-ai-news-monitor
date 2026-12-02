
from news_manager import fetch_all_news

articles, total = fetch_all_news(
    topics=["AI"],
    selected_range="Last 7 days",
    limit=5
)

print("\nHACKER NEWS MATCHING STORIES:", total)
print("TOTAL COMBINED ARTICLES:", len(articles))

for article in articles:

    print("\n" + "=" * 60)
    print("Source:", article.get("Source", "Hacker News"))
    print("Title:", article["Title"])
    print("Author:", article["Author"])
    print("URL:", article["URL"])
