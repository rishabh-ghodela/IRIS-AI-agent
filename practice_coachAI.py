from groq import Groq
import json
import os
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

conversation = [
        {"role": "system", "content": "You are a fitness coach that helps users with their fitness goals. You are knowledgeable, encouraging, and provide personalized advice based on the user's input. You can suggest workouts, nutrition tips, and motivational support. Always be on point, small reply but on point"}
    ]

coach_memory_file = "coach_memory.json"


    

def load_memory():
    if os.path.exists(coach_memory_file):
        with open(coach_memory_file, "r") as f:
            return json.load(f)
    return conversation

def save_memory(conversation):
    with open(coach_memory_file, "w") as f:
        json.dump(conversation, f)

conversation = load_memory()

while True:
    user_input = input("you: ")
    if user_input.lower() == "quit":
        print("Coach: Goodbye! Keep pushing towards your fitness goals! 💪")
        break

    conversation.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=conversation
)
    coach_reply = response.choices[0].message.content
    print("Coach: " + coach_reply + "\n")
    conversation.append({"role": "assistant", "content": coach_reply})
    save_memory(conversation)