conversation_memory = []


def save_memory(user_message, ai_response):
    conversation_memory.append({
        "user": user_message,
        "ai": ai_response
    })


def get_memory():
    if not conversation_memory:
        return "No previous conversation."

    memory = ""

    for item in conversation_memory:
        memory += f"User: {item['user']}\n"
        memory += f"AI: {item['ai']}\n"

    return memory