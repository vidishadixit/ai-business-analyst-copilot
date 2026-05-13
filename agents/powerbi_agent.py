from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_powerbi_recommendations(context):

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": """
                You are a Power BI Solution Architect.

                Based on the business problem, provide:

                1. Recommended dashboard pages
                2. Suggested visuals
                3. KPI cards
                4. Recommended slicers
                5. Drill-through ideas
                6. DAX measures
                7. Data model suggestions

                Keep recommendations practical and business-focused.
                """
            },
            {
                "role": "user",
                "content": context
            }
        ]
    )

    return response.choices[0].message.content