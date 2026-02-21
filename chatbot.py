import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ai_chatbot():
    print("🤖 AI ChatBot: Hello! Type 'bye' to exit.")
    
    while True:
        user_input = input("You: ")

        if user_input.lower() == "bye":
            print("🤖 AI ChatBot: Goodbye!")
            break

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": user_input}
            ]
        )

        print("🤖 AI:", response.choices[0].message.content)

ai_chatbot()
