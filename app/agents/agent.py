import os
from openai import OpenAI

class Agent:
    def __init__(self):
        self.client = OpenAI(
            api_key = os.getenv("API_KEY"),
            base_url = os.getenv("BASE_URL")
        )
    
    def chat(self, message: str) -> str:
        response = self.client.chat.completions.create(
            model=os.getenv("MODEL_NAME"),
            messages=[{
                "role": "user",
                "content": message
            }]
        )

        return response.choices[0].message.content

