from groq import Groq
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_dashboard_recommendations(context):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": """
                You are a Power BI and Business Intelligence expert.

                Based on the business problem and analysis, provide:

                1. Recommended KPIs
                2. Recommended dashboard visuals
                3. Suggested slicers/filters
                4. Business insights stakeholders should monitor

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