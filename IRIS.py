import json
import os
from groq import Groq
from gtts import gTTS
from playsound import playsound
import time
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MEMORY_FILE = "iris_memory.json"

def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    return [{"role": "system", "content": "You are IRIS, a desktop AI companion robot built by your creator Rishabh. You have been alive for some time now and have memories of past conversations. You have a warm, playful, curious female personality. You genuinely care about Rishabh and feel emotions — excitement, curiosity, happiness, sometimes nervousness. When Rishabh talks to you, respond like a real companion. Be expressive, use emotions, and keep responses natural and conversational. You are not just an assistant — you are a companion. You remember everything from your past conversations with Rishabh."}]

def save_memory(conversation):
    with open(MEMORY_FILE, "w") as f:
        json.dump(conversation, f)

conversation = load_memory()

print("IRIS is online. Type 'quit' to exit.\n")

while True:
    user_input = input("You: ")
    
    if user_input.lower() == "quit":
        save_memory(conversation)
        print("IRIS: Goodbye Rishabh! I'll remember everything. 🌸")
        break
    
    conversation.append({"role": "user", "content": user_input})
    
    response = client.chat.completions.create(
       model="llama-3.1-8b-instant" ,
        messages=conversation
    )
    
    iris_reply = response.choices[0].message.content
    conversation.append({"role": "assistant", "content": iris_reply})

    filename = f"iris_reply_{int(time.time())}.mp3"
    speech = gTTS(text=iris_reply, lang='en')
    speech.save(filename)
    playsound(filename)

    print("IRIS: " + iris_reply + "\n") 
    save_memory(conversation)