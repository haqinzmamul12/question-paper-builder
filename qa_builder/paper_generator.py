import os
import re
import random
from typing import List, Tuple
from langchain_cohere.chat_models import ChatCohere 

from dotenv import load_dotenv 
load_dotenv()
COHERE_API_KEY =os.getenv("COHERE_API_KEY")
os.environ['COHERE_API_KEY'] =COHERE_API_KEY

prompt_path =os.path.join(os.path.dirname(__file__),'..','prompts','question_prompt.txt')
normalized_path =os.path.normpath(prompt_path)
with open(prompt_path, 'r', encoding='utf-8') as f:
    PROMPT_TEMPLATE = f.read()


def extract_marks(text):
    match = re.search(r'\((\d+)\s*marks?\)', text, re.IGNORECASE)
    return int(match.group(1)) if match else 0

def generate_questions(
    chunks: List[str],
    total_questions: int,
    total_marks: int
) -> List[Tuple[str, int]]:
    
    allowed_marks_list =[1,2,3,5],
    max_questions_per_chunk = 1,

    llm = ChatCohere(model="command-a-03-2025")
    generated_questions = []

    # Shuffle chunks to distribute question generation fairly
    chunk_order = list(range(len(chunks)))
    random.shuffle(chunk_order)

    # Keep track of which chunk to call next in round robin fashion
    chunk_idx = 0
    pending_marks =total_marks
    questions_generated =0
    marks_used =[]
    pending_questions =total_questions

    while pending_marks>0 and len(generated_questions)<total_questions:
        current_chunk_i = chunk_order[chunk_idx]
        chunk_text = chunks[current_chunk_i]


        prompt = PROMPT_TEMPLATE.format(
            total_questions=total_questions,
            total_marks=total_marks,
            questions_generated =questions_generated,
            marks_used =marks_used,
            pending_questions =pending_questions,
            pending_marks =pending_marks,
            allowed_marks_list=allowed_marks_list,
            max_questions_per_chunk=max_questions_per_chunk,
            chunk_text=chunk_text,
        )

        # Call the LLM
        response = llm.predict(prompt).strip()
        generated_questions.append(response)
        m =extract_marks(response)
        marks_used.append(m)
        pending_marks -=m 
        questions_generated +=1 
        pending_questions -=1
        print("Call")
        print(response)
        
    return generated_questions

