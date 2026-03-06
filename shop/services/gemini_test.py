import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gemini_shop.settings')
django.setup()

from shop.services.gemini_rerank import test_gemini_connection


def test_gemini():
    print("=" * 50)
    print("Testing Gemini API Connection")
    print("=" * 50)
    
    api_key = os.getenv('GEMINI_API_KEY')
    print(f"\nAPI Key configured: {bool(api_key)}")
    if api_key and api_key != 'your_api_key_here':
        print(f"API Key: {api_key[:10]}...")
    else:
        print("Please add your GEMINI_API_KEY to the .env file")
        print("Get your API key from: https://aistudio.google.com/app/apikey")
    
    print("\n" + "-" * 50)
    result = test_gemini_connection()
    print("-" * 50)
    
    if result:
        print("\n SUCCESS: Gemini API is working!")
    else:
        print("\n FAILED: Could not connect to Gemini API")
        print("Please check:")
        print("1. Your API key is correctly set in .env")
        print("2. You have an active Google Cloud project")
        print("3. Gemini API is enabled in your project")
    
    print("=" * 50)
    return result


if __name__ == "__main__":
    test_gemini()
