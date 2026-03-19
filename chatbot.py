import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=API_KEY)


def chat(personnality):
    print(f"\nChatbot is ready! Personnality: {personnality}")
    print(f"Type 'quit' to exit")
    history = []
    
    while True:
        user_input = input("You: ")
        if user_input.lower() == 'quit':
            print("Goodbye!")
            break
        history.append({"role":"user","content": user_input})
        response = client.responses.create(
            model="gpt-5.4",
            input=history
        )
        reply = response.output[0].content[0].text
        history.append({"role":"assistant","content": reply})

personnality = input("Choose a personnality (friend/tutor/assistant): ").lower()
chat(personnality)