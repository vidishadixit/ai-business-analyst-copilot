from groq import Groq
from dotenv import load_dotenv
import os

# Load env variables
load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def analyze_requirement(problem):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": """
                You are a senior Business Analyst.

                Analyze the business problem and provide:
                1. Possible causes
                2. Stakeholder questions
                3. KPIs to analyze
                """
            },
            {
                "role": "user",
                "content": problem
            }
        ]
    )

    return response.choices[0].message.content