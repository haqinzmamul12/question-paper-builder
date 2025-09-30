import streamlit as st
from qa_builder.text_extractor import extract_text 
from qa_builder.text_splitter import split_text 
from qa_builder.paper_generator import generate_questions


# Function to convert questions to formatted paper layout
def format_paper_html(school_name, subject, total_marks, questions):
    html = f"""
    <div style="border: 1px solid black; padding: 20px; background-color: white; font-family: Arial, sans-serif;">
        <div style="text-align: center;">
            <h2 style="margin-bottom: 0;">{school_name}</h2>
            <h4 style="margin-top: -18px;"><b>Subject:</b> {subject} &nbsp;&nbsp;&nbsp; <b>Total Marks:</b> {total_marks}</h4>
        </div>
        <hr style="border: none; border-top: 1px dotted black; margin-top: 10px;">
"""

    for q in questions:
        html += f"<p style='margin: 8px 0;'>{q.strip()}</p>"
    return html


# Streamlit UI
st.title("📝 Question Paper Generator")

school_name = "D.R.M Public School, Gurgaon Haryana, 1221004"
subject = st.text_input("Enter Subject Name", value="English")
total_marks = st.number_input("Enter Total Marks", min_value=1, max_value=100, value=40)
total_questions = st.number_input("Enter Number of Questions", min_value=1, max_value=50, value=10)

uploaded_file = st.file_uploader("Upload PDF File (Content for Questions)", type=["pdf"])

if st.button("Generate Question Paper"):
    if uploaded_file is not None:
        file_type = uploaded_file.name.split(".")[-1].lower()
        full_text =extract_text(uploaded_file, file_type)
        chunks = split_text(full_text)
        questions =generate_questions(chunks, total_questions, total_marks)

        # Format paper
        formatted_html = format_paper_html(school_name, subject, total_marks, questions)
        st.markdown(formatted_html, unsafe_allow_html=True)


        # Download button
        #st.download_button("📄 Download Question Paper", formatted_paper.encode(), file_name="question_paper.txt")

    else:
        st.warning("Please upload a PDF file.")
