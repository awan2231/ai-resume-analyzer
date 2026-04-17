from groq import Groq
from dotenv import load_dotenv
import os
import json
import re

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def analyze_resume(resume_text: str):
    prompt = f"""
    You are an expert resume reviewer and ATS (Applicant Tracking System) specialist.
    
    Analyze the following resume and provide a detailed response in this exact JSON format:
    {{
        "ats_score": <number from 0 to 100>,
        "summary": "<2-3 sentence overall summary>",
        "strengths": ["<strength 1>", "<strength 2>", "<strength 3>"],
        "weaknesses": ["<weakness 1>", "<weakness 2>", "<weakness 3>"],
        "missing_keywords": ["<keyword 1>", "<keyword 2>", "<keyword 3>"],
        "suggestions": ["<suggestion 1>", "<suggestion 2>", "<suggestion 3>"]
    }}
    
    Only respond with the JSON. No extra text.
    
    Resume:
    {resume_text}
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    
    raw = response.choices[0].message.content
    
    # Remove backticks if present
    cleaned = re.sub(r"```json|```", "", raw).strip()
    
    # Parse into real Python dictionary
    result = json.loads(cleaned)
    
    return result