import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def ask_gemini(context, question):

    prompt = f"""
You are an AI Document Assistant.

Use ONLY the information provided below.

If the answer is not present in the document,
reply:
"I couldn't find that information in the document."

Document:

{context}

Question:

{question}

Answer:
"""

    response = model.generate_content(prompt)

    return response.text
