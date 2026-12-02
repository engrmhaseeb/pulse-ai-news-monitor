import re
from collections import Counter


STOP_WORDS = {
    "the", "is", "in", "and", "to", "of", "a",
    "for", "on", "with", "how", "what", "new",
    "from", "are", "this", "that", "by", "an",
    "as", "at", "it", "be", "will", "your",
    "ai", "using", "use", "can", "more",
    "its", "their", "about", "after", "into",
    "than", "over", "under", "when", "why",
    "was", "were", "has", "have", "had",
    "you", "we", "our", "they", "them",
}


def get_trending_keywords(articles, top_n=10):
    """
    Count meaningful individual words in retrieved article titles.

    This describes the current search results; it is not a global
    measure of internet-wide trends.
    """

    words = []

    for article in articles:
        title = str(article.get("Title", "")).lower()
        title_words = re.findall(r"\b[a-zA-Z0-9]+\b", title)

        for word in title_words:
            if len(word) > 2 and word not in STOP_WORDS:
                words.append(word)

    return Counter(words).most_common(top_n)
