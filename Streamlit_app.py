import streamlit as st
from dotenv import load_dotenv

from orchestrator.workflow import run_workflow
from utils.pdf_generator import generate_pdf

# Load env variables
load_dotenv()

# UI
st.title("AI Business Analyst Copilot")

# User input
problem = st.text_area(
    "Enter Business Problem",
    height=150
)

# Upload requirement document
uploaded_file = st.file_uploader(
    "Upload Requirement Document",
    type=["pdf"]
)

# Store extracted text
document_text = ""

# Extract PDF text
if uploaded_file is not None:

    import PyPDF2

    pdf_reader = PyPDF2.PdfReader(uploaded_file)

    for page in pdf_reader.pages:

        extracted = page.extract_text()

        if extracted:
            document_text += extracted[:3000]

    st.success("Document uploaded successfully!")

    # Preview
    st.subheader("Document Preview")

    st.write(document_text[:2000])

# Analyze button
if st.button("Analyze"):

    with st.spinner("AI Agents Working..."):

        # Combine user input + document
        combined_input = f"""
        Business Problem:
        {problem}

        Uploaded Document Content:
        {document_text}
        """

        # Run workflow
        results = run_workflow(combined_input)

        # Requirement Analysis
        st.header("Requirement Analysis")
        st.write(results["requirements"])

        # User Stories
        st.header("User Stories")
        st.write(results["user_stories"])

        # SQL Suggestions
        st.header("SQL Suggestions")
        st.write(results["sql"])

        # SQL Execution
        st.header("SQL Execution Results")

        import sqlite3
        import pandas as pd

        try:

            # Connect DB
            conn = sqlite3.connect("sales.db")

            # Generated SQL
            query = results["sql"]

            # Execute query
            df = pd.read_sql(query, conn)

            # Show results
            st.dataframe(df)

            conn.close()

        except Exception as e:

            st.error(f"SQL Execution Error: {e}")

        # Dashboard Recommendations
        st.header("Dashboard Recommendations")
        st.write(results["dashboard"])

        # Power BI Recommendations
        st.header("Power BI Recommendations")
        st.write(results["powerbi"])

        # BRD
        st.header("Business Requirement Document (BRD)")
        st.write(results["brd"])

        # Generate PDF
        pdf_file = generate_pdf(results["brd"])

        # Download PDF
        with open(pdf_file, "rb") as file:

            st.download_button(
                label="Download BRD as PDF",
                data=file,
                file_name="AI_Generated_BRD.pdf",
                mime="application/pdf"
            )