from groq import Groq
from dotenv import load_dotenv
import os

# Load env variables
load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_sql(problem):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": """
                You are a SQL expert.

                Generate ONLY valid SQLite SQL query.

                Do not include:
                - explanations
                - markdown
                - comments
                - extra text
                """
            },
            {
                "role": "user",
                "content": problem
            }
        ]
    )

    return response.choices[0].message.content