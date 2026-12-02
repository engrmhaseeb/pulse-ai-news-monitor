
from database import (
    create_database,
    save_summary,
    get_summary
)

create_database()

# Sample AI summary (no Gemini API call needed)
sample_result = {
    "summary": "Artificial intelligence is changing mathematics.",
    "key_points": [
        "AI can assist mathematical research.",
        "Human verification remains important.",
        "AI raises questions about research credit."
    ],
    "why_it_matters": "It may change how mathematical discoveries are made.",
    "topics": [
        "Artificial Intelligence",
        "Mathematics"
    ],
    "summary_basis": "Full article"
}

article_id = "test_article_001"

# Save the sample summary
save_summary(article_id, sample_result)

# Retrieve the saved summary
saved_result = get_summary(article_id)

print("RETRIEVED SUMMARY:")
print(saved_result)

print("\nKEY POINTS:")
for point in saved_result["key_points"]:
    print("-", point)

print("\nTOPICS:")
for topic in saved_result["topics"]:
    print("-", topic)
