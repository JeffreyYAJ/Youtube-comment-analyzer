from google import genai
from google.genai import types

def analyze_comments(api_key , comments) -> str:
    client = genai.Client(api_key = api_key)
    prompt = f"""You are given YouTube comments about a video. Return a JSON response with:
- qualityScore (1-10)
- totalComments
- summary
- sentiment (Excellent | Neutral | Bad)

Comments:
{comments}
"""
    contents = [types.Content(role ="user", parts=[types.Part.from_text(prompt)],)]
    response = client.models.generate_content(model="gemini-3-flash-preview", contents = contents)
    
    text = response.text.strip()
    
    if text.startswith("```"):
        text = text.split("```")[1].lstrip("json").strip()
    return text


