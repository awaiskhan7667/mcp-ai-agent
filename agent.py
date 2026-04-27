# agent.py
from mcp_client import get_context
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
client = OpenAI()

def summarize_code(repo, file_path):
    context = get_context(repo, file_path)

    if not context:
        return "No data found"

    code = context["content"]

    prompt = f"""
    You are a helpful AI assistant.

    Summarize the following code in simple terms:

    {code[:3000]}   # limit for safety
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content


print(summarize_code("awaiskhan7667/diabetic_prediction", "README.md"))
