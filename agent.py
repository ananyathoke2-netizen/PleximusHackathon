from dotenv import load_dotenv
from google import genai
from google.genai import types

from calculator import calculator
from tasks import add_task, show_tasks
from memory import save_memory, get_memory

load_dotenv()

client = genai.Client()


# ---------- AI AGENT ----------
chat = client.chats.create(
    model="gemini-3.6-flash",
    config=types.GenerateContentConfig(
        tools=[
            calculator,
            add_task,
            show_tasks
        ]
    )
)


print("🤖 SmartDesk AI is ready!")
print("Type 'exit' to quit.\n")


# ---------- CHAT LOOP ----------
while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye! 👋")
        break

    try:
        print("⏳ Thinking...")

        response = chat.send_message(user_input)

        print("AI:", response.text)

        # Save conversation
        save_memory(user_input, response.text)

    except Exception as e:
        print("❌ Error:", e)