import os
import json
from openai import OpenAI
from dotenv import load_dotenv
from models import PaperSchema

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

def generate_paper(prompt_details):
    # This Skeleton forces the AI to follow your keys exactly
    json_skeleton = {
        "schoolName": "...", "examName": "...", "className": "...", 
        "subject": "...", "session": "...", "date": "...", 
        "timeAllowed": "...", "totalMarks": 80,
        "sections": [
            {
                "sectionName": "...", 
                "questions": [
                    {"questionNumber": 1, "questionText": "...", "marks": 1, "requiresDiagram": False, "answer": "..."}
                ]
            }
        ]
    }

    system_instruction = (
        "Act as a CBSE Paper Setter. You MUST return a JSON object following this EXACT structure: "
        f"{json.dumps(json_skeleton)} \n"
        "1. Section A: Biology, Section B: Chemistry, Section C: Physics. "
        "2. Ensure questions are random and specific to the requested topics."
    )
    
    user_message = (
        f"Generate a {prompt_details['subject']} paper for Class {prompt_details['class_name']}. "
        f"Topics: {prompt_details['topic']}. Total Marks: {prompt_details['total_marks']}."
    )
    
    response = client.chat.completions.create(
        model="google/gemini-2.0-flash-001",
        messages=[
            {"role": "system", "content": system_instruction},
            {"role": "user", "content": user_message}
        ],
        response_format={"type": "json_object"} 
    )
    
    raw_content = response.choices[0].message.content
    paper_json = json.loads(raw_content)

    if isinstance(paper_json, list):
        paper_json = paper_json[0]

    # This will now work even if the AI uses "question_number" or "q_no" 
    # because of the AliasChoices we added to models.py
    return PaperSchema(**paper_json)