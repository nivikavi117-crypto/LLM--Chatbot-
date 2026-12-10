import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing!")

host = "generativelanguage." + "googleapis.com"
url = f"https://{host}/v1beta/models/gemini-3.5-flash-lite:generateContent"

headers = {
    "x-goog-api-key": api_key,
    "Content-Type": "application/json"
}

print("=" * 48)
print("      PYTHON AI CHATBOT")
print("=" * 48)
print()

user_name = input("Enter your name: ").strip()
if not user_name:
    user_name = "User"

print(f"\nWelcome {user_name}!")
print("Ask me anything. Type 'exit' to quit.")

while True:
    question = input(f"\n{user_name}: ").strip()

    if question.lower() == "exit":
        print("\nThank you for using the chatbot!")
        break

    if not question:
        continue

    data = {
        "contents": [
            {
                "parts": [{"text": question}]
            }
        ]
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            json=data,
            timeout=120
        )

        if response.status_code != 200:
            print(f"\nError {response.status_code}: {response.text}")
            continue

        result = response.json()
        answer = result["candidates"][0]["content"]["parts"][0]["text"]

        print("\nAI:")
        print(answer)

    except requests.exceptions.RequestException as error:
        print("\nAPI request failed:", error)

    except (KeyError, IndexError, TypeError):
        print("\nUnexpected API response structure.")