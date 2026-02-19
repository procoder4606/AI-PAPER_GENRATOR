import streamlit as st
from gemini_engine import generate_paper
from doc_generator import create_word_file

st.set_page_config(page_title="AI CBSE Paper Gen", layout="wide")
st.title("Smart CBSE Question Paper Generator")

with st.sidebar:
    st.header("Custom Paper Settings")
    school = st.text_input("School Name", "Sainik School Rewa")
    # You can now choose any subject
    subject = st.selectbox("Subject", ["Science", "Mathematics", "Social Science", "English"])
    grade = st.selectbox("Class", ["VI", "VII", "VIII", "IX", "X", "XI", "XII"])
    marks = st.number_input("Total Marks", min_value=10, max_value=100, value=80)
    
    st.subheader("Syllabus Focus")
    # The AI will pick random questions from these specific topics
    topic = st.text_area("Enter Topics (e.g., 'Cell Structure', 'Motion', 'Acids and Bases')", 
                         placeholder="Type topics here...")

if st.button("Generate Random Topic-Based Paper"):
    if not topic:
        st.error("Please enter some topics first!")
    else:
        payload = {
            "school": school, 
            "subject": subject, 
            "class_name": grade, 
            "topic": topic, 
            "total_marks": marks,
            "session": "2025-26", 
            "date": "TBD"
        }
        
        try:
            with st.spinner(f"AI is selecting random {subject} questions for Class {grade}..."):
                paper_data = generate_paper(payload)
                
                output_file = "custom_cbse_paper.docx"
                create_word_file(paper_data, output_file)
                
                st.success("Paper Generated Successfully!")
                with open(output_file, "rb") as f:
                    st.download_button("Download Word File", f, file_name=f"{subject}_Class_{grade}.docx")
        except Exception as e:
            st.error(f"Error: {e}")