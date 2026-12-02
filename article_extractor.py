
import requests
import trafilatura


def extract_article_text(url):
    """
    Download a webpage and extract its main article text.

    Returns:
        Extracted article text if valid, otherwise None.
    """

    try:
        response = requests.get(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (compatible; AINewsMonitor/1.0)"
            },
            timeout=20
        )

        response.raise_for_status()

        # Check whether the response contains HTML.
        content_type = response.headers.get(
            "Content-Type", ""
        ).lower()

        if "html" not in content_type:
            print("Not an HTML webpage.")
            return None

        # Extract the main article.
        article_text = trafilatura.extract(
            response.text,
            include_comments=False,
            include_tables=False,
            favor_precision=True
        )

        if not article_text:
            print("No article content could be extracted.")
            return None

        article_text = article_text.strip()

        # Basic length validation.
        if len(article_text) < 500:
            print("Extracted content is too short.")
            return None

        # Detect common access-denied and login messages.
        invalid_phrases = [
            "access denied",
            "403 forbidden",
            "please log in",
            "sign in to continue",
            "enable javascript to continue",
            "subscribe to continue reading",
        ]

        text_lower = article_text.lower()

        if any(
            phrase in text_lower
            for phrase in invalid_phrases
        ):
            print("The webpage appears to restrict access.")
            return None

        return article_text

    except requests.RequestException as error:
        print(f"Website request failed: {error}")
        return None

    except Exception as error:
        print(f"Article extraction failed: {error}")
        return None
