from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client()
history = []

while True:
    question = input("You : ")
    
    if question == "exit":
        break
    history.append(types.Content(role="user", parts=[types.Part(text=question)]))
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=history,
        
    )
    print("Bot : ", response.text)
    history.append(types.Content(role="model", parts=[types.Part(text=response.text)]))