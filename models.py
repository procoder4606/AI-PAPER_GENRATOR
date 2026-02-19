from pydantic import BaseModel, Field, AliasChoices
from typing import List, Optional

class MatchPair(BaseModel):
    left_item: str = Field(validation_alias=AliasChoices("left_item", "leftItem", "left"))
    right_item: str = Field(validation_alias=AliasChoices("right_item", "rightItem", "right"))

class Question(BaseModel):
    q_no: int = Field(validation_alias=AliasChoices("q_no", "questionNumber", "question_number"))
    text: str = Field(validation_alias=AliasChoices("text", "questionText", "question_text"))
    options: Optional[List[str]] = None
    match_items: Optional[List[MatchPair]] = Field(default=None, validation_alias=AliasChoices("matchItems", "match_items"))
    marks: int = Field(default=1)
    requires_diagram: bool = Field(default=False, validation_alias=AliasChoices("requiresDiagram", "requires_diagram", "diagram_required"))
    internal_choice: Optional[str] = Field(default=None, validation_alias=AliasChoices("internal_choice", "internalChoice", "or_question")) 
    answer: str = Field(validation_alias=AliasChoices("answer", "correct_answer", "solution"))

class Section(BaseModel):
    title: str = Field(validation_alias=AliasChoices("title", "sectionName", "section_title"))
    questions: List[Question]

class PaperSchema(BaseModel):
    school_name: str = Field(validation_alias=AliasChoices("school_name", "schoolName", "school"))
    exam_name: str = Field(validation_alias=AliasChoices("exam_name", "examName", "exam"))
    class_name: str = Field(validation_alias=AliasChoices("class_name", "className", "class"))
    subject: str
    session: str
    date: str
    time_allowed: str = Field(validation_alias=AliasChoices("time_allowed", "timeAllowed", "duration"))
    total_marks: int = Field(validation_alias=AliasChoices("total_marks", "totalMarks", "max_marks"))
    sections: List[Section]