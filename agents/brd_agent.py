from groq import Groq
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_brd(context):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": """
                You are a Senior Business Analyst.

                Generate a professional Business Requirement Document (BRD).

                Include:
                1. Project Overview
                2. Business Problem
                3. Objectives
                4. Functional Requirements
                5. User Stories
                6. KPIs
                7. Dashboard Recommendations
                8. Assumptions
                9. Risks

                Keep it structured and professional.
                """
            },
            {
                "role": "user",
                "content": context
            }
        ]
    )

    return response.choices[0].message.content