import json
import ollama

def generate_content(notes):

    prompt = f"""
Generate content for a YouTube Short.

Topic:
{notes}

Return ONLY valid JSON:

{{
  "title": "title",
  "description": "description",
  "hashtags": [
    "#shorts",
    "#viral",
  ]
}}
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    text = response["message"]["content"]

    text = text.replace("```json", "")
    text = text.replace("```", "")
    text = text.strip()

    return json.loads(text)