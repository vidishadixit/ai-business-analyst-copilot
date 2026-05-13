from groq import Groq
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Create Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# User input
problem = input("Enter business problem: ")

# AI response
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "system",
            "content": """
            You are an AI Business Analyst assistant.

            Analyze business problems and provide:
            1. Possible causes
            2. Questions to ask stakeholders
            3. KPIs to analyze
            4. Suggested dashboard visuals
            """
        },
        {
            "role": "user",
            "content": problem
        }
    ]
)

# Print result
print("\nAI Analysis:\n")
print(response.choices[0].message.content)