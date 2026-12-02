
import sqlite3
import json
from datetime import datetime

DATABASE_NAME = "news_monitor.db"


def get_connection():
    return sqlite3.connect(DATABASE_NAME)


def create_database():
    connection = get_connection()
    cursor = connection.cursor()

    # 1. Table for AI-generated article summaries
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS article_summaries (
            article_id TEXT PRIMARY KEY,
            summary TEXT,
            key_points TEXT,
            why_it_matters TEXT,
            topics TEXT,
            summary_basis TEXT,
            generated_at TEXT
        )
    """)

    # 2. Table for saved articles
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS saved_articles (
            article_id TEXT PRIMARY KEY,
            title TEXT,
            author TEXT,
            url TEXT,
            points INTEGER,
            created_at TEXT
        )
    """)

    # 3. Table for search history
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS search_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT,
            date_range TEXT,
            searched_at TEXT
        )
    """)

    connection.commit()
    connection.close()


# Save a bookmarked article
def save_article(article_id, article):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO saved_articles
        (article_id, title, author, url, points, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        str(article_id),
        article.get("Title", ""),
        article.get("Author", ""),
        article.get("URL", ""),
        int(article.get("Points") or 0),
        article.get("Created At", ""),
    ))

    connection.commit()
    connection.close()


# Retrieve bookmarked articles
def get_saved_articles():
    connection = get_connection()
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM saved_articles
        ORDER BY rowid DESC
    """)

    rows = cursor.fetchall()
    articles = {}

    for row in rows:
        article_id = row["article_id"]

        articles[article_id] = {
            "Title": row["title"],
            "Author": row["author"],
            "URL": row["url"],
            "Points": row["points"],
            "Created At": row["created_at"],
            "Object_ID": article_id,
        }

    connection.close()
    return articles


# Delete one bookmarked article
def delete_article(article_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM saved_articles WHERE article_id = ?",
        (str(article_id),),
    )

    connection.commit()
    connection.close()


# Delete all bookmarked articles
def clear_saved_articles():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("DELETE FROM saved_articles")

    connection.commit()
    connection.close()


# Save search history
def save_search(topic, date_range):
    connection = get_connection()
    cursor = connection.cursor()

    searched_at = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    cursor.execute("""
        INSERT INTO search_history
        (topic, date_range, searched_at)
        VALUES (?, ?, ?)
    """, (topic, date_range, searched_at))

    connection.commit()
    connection.close()


# Retrieve search history
def get_search_history():
    connection = get_connection()
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM search_history
        ORDER BY id DESC
        LIMIT 20
    """)

    rows = cursor.fetchall()

    history = [
        {
            "Topic": row["topic"],
            "Date Range": row["date_range"],
            "Searched At": row["searched_at"],
        }
        for row in rows
    ]

    connection.close()
    return history


# Delete all search history
def clear_search_history():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("DELETE FROM search_history")

    connection.commit()
    connection.close()

# Save an AI-generated article summary
def save_summary(article_id, result):
    connection = get_connection()
    cursor = connection.cursor()

    generated_at = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    cursor.execute("""
        INSERT OR REPLACE INTO article_summaries
        (
            article_id,
            summary,
            key_points,
            why_it_matters,
            topics,
            summary_basis,
            generated_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        str(article_id),
        result.get("summary", ""),
        json.dumps(result.get("key_points", [])),
        result.get("why_it_matters", ""),
        json.dumps(result.get("topics", [])),
        result.get("summary_basis", ""),
        generated_at,
    ))

    connection.commit()
    connection.close()


# Retrieve a previously generated AI summary
def get_summary(article_id):
    connection = get_connection()
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM article_summaries
        WHERE article_id = ?
    """, (str(article_id),))

    row = cursor.fetchone()
    connection.close()

    if row is None:
        return None

    return {
        "summary": row["summary"],
        "key_points": json.loads(row["key_points"] or "[]"),
        "why_it_matters": row["why_it_matters"],
        "topics": json.loads(row["topics"] or "[]"),
        "summary_basis": row["summary_basis"],
        "generated_at": row["generated_at"],
    }


if __name__ == "__main__":
    create_database()
    print("Database initialized successfully!")
