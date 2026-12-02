
from summarizer import summarize_article


# Sample article for testing
article = {
    "Title": "How Artificial Intelligence Is Transforming Healthcare",
    "Author": "Technology Reporter",
    "Source": "Sample Technology News",
    "URL": "https://example.com/ai-healthcare",
    "Description": """
    Artificial intelligence is increasingly being used in healthcare.
    Machine learning systems can analyze medical images, help doctors
    identify diseases, and support clinical decision-making.
    Researchers are also exploring AI tools for drug discovery and
    personalized treatment. However, concerns remain about patient
    privacy, data quality, accuracy, and the need for human oversight.
    Healthcare organizations must carefully evaluate these systems
    before using them in clinical environments.
    """
}


try:
    print("Generating article summary...")

    result = summarize_article(article)

    print("\n" + "=" * 60)
    print("AI-GENERATED ARTICLE SUMMARY")
    print("=" * 60)

    print("\nTitle:")
    print(result["title"])

    print("\nSource:")
    print(result["source"])

    print("\nSummary:")
    print(result["summary"])

    print("\nKey Points:")

    for point in result["key_points"]:
        print("-", point)

    print("\nWhy It Matters:")
    print(result["why_it_matters"])

    print("\nTopics:")

    for topic in result["topics"]:
        print("-", topic)

    print("\nSummary Basis:")
    print(result["summary_basis"])

    print("\n" + "=" * 60)
    print("TEST COMPLETED SUCCESSFULLY")

except Exception as error:
    print("\nSUMMARY TEST FAILED")
    print("Error:", error)
