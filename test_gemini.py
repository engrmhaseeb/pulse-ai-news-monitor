import os
from dotenv import load_dotenv
from google import genai

# Load the API key from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API key not found. Check your .env file.")

else:
    try:
        # Connect to Gemini
        client = genai.Client(api_key=api_key)

        # Send a test request
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents="Explain artificial intelligence in three simple sentences."
        )

        print("\nGemini API connected successfully!")
        print("\nGemini's response:")
        print(response.text)

    except Exception as error:
        print("\nSomething went wrong:")
        print(error)