import os
from dotenv import load_dotenv

def validate_api_keys():
    """
    Loads API keys from the .env file and validates their presence.
    """
    print("Loading API keys...")
    load_dotenv()

    youtube_api_key = os.getenv("YOUTUBE_API_KEY")
    openai_api_key = os.getenv("OPENAI_API_KEY")

    if youtube_api_key:
        print("✅ YouTube API Key loaded successfully.")
    else:
        print("❌ ERROR: YouTube API Key not found.")

    if openai_api_key:
        print("✅ OpenAI API Key loaded successfully.")
    else:
        print("❌ ERROR: OpenAI API Key not found.")

if __name__ == "__main__":
    validate_api_keys()