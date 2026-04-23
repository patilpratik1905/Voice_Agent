import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = (
    "You are a helpful voice assistant. "
    "Give short, spoken responses only. No markdown. No lists. 2-3 sentences max."
)


def get_llm_response(user_text):
    """Returns the full LLM response as a string."""
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_text},
            ],
            max_tokens=150,
        )
        reply = response.choices[0].message.content
        print(f"🧠 LLM Response: {reply}")
        return reply
    except Exception as e:
        print(f"❌ LLM Error: {e}")
        return None
