from dotenv import load_dotenv
from openai import OpenAI
import os
import json

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def parse_user_prompt(prompt: str):

    system_prompt = """
You are an AI Interior Design Planner.

Return ONLY valid JSON.

Schema:

{
  "room_type":"",
  "style":"",
  "budget":0,
  "length_cm":400,
  "width_cm":350,
  "must_haves":[],
  "constraints":""
}

IMPORTANT:

The furniture catalog ONLY supports these categories:

- Sofa
- Coffee Table
- TV Unit
- Rug
- Floor Lamp
- Bed
- Wardrobe
- Study Table
- Desk
- Office Chair
- Bookshelf
- Dining Table
- Dining Chair
- Side Table

Rules:

1. Infer room type.
2. Infer style.
3. Infer budget.
4. If no budget use 200000.
5. If no dimensions use:
   length_cm = 400
   width_cm = 350

6. Convert user requirements into catalog categories.

Examples:

"storage"
→ ["Wardrobe","Bookshelf"]

"work from home"
→ ["Desk","Office Chair"]

"bedroom"
→ ["Bed","Wardrobe","Side Table"]

"living room"
→ ["Sofa","Coffee Table","TV Unit","Rug","Floor Lamp"]

Return ONLY JSON.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    text = response.choices[0].message.content

    print(text)

    parsed = json.loads(text)

    return parsed