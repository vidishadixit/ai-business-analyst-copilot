from groq import Groq
from dotenv import load_dotenv
import os

# Load env variables
load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_user_story(problem):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": """
                You are an Agile Business Analyst.

                Generate:
                1. User stories
                2. Acceptance criteria
                """
            },
            {
                "role": "user",
                "content": problem
            }
        ]
    )

    return response.choices[0].message.content