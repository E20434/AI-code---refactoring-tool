import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_with_ai(code, smells, metrics):

    prompt = f"""
You are a senior software engineer.

Analyze this Python code and improve it.

Code:
{code}

Detected Issues:
{smells}

Metrics:
{metrics}

Tasks:
1. Explain the issues clearly
2. Suggest improvements
3. Provide a cleaner refactored version of the code
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content