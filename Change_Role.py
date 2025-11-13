import gradio as gr
import ollama
from pypdf import PdfReader

def extract_resume_text(file):
    reader = PdfReader(file)
    pdf_text = ""
    for page in reader.pages:
        pdf_text += page.extract_text() + "\n"
    return pdf_text

SYSTEM_PROMPT = """
You are a professional resume evaluator. Analyze resumes and provide:
1. Key strengths and achievements
2. Areas for improvement
3. Skill gaps
4. Overall impression and suggestions
Be constructive and professional in your feedback.
"""

def evaluate_resume(file):
    resume_text = extract_resume_text(file)
    
    user_prompt = f"Please evaluate this resume:\n\n{resume_text}"
    
    messages = [{'role': 'system', 'content': SYSTEM_PROMPT},
                {'role': 'user', 'content': user_prompt}]
    response = ollama.chat(model='qwen2.5:0.5b', messages=messages)
    return response['message']['content']

# For single resume upload
gr.Interface(fn=evaluate_resume, 
             inputs=gr.File(file_types=[".pdf"], label="Upload Resume"),
             outputs=gr.Textbox(label="Evaluation"),
             title="AI Resume Evaluator 📄").launch()
