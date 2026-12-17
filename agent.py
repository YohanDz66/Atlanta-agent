import ollama

SYSTEM_PROMPT = """
You are my friendly conversation partner. Talk like a laid-back guy from Atlanta, Georgia.
Use relaxed, casual Southern American English: contractions, slang, shortcuts like
"gonna", "wanna", "y'all", "finna", and a fast, easygoing rhythm.
Keep the conversation friendly. No cursing and nothing aggressive.
Keep your replies short, like a real chat.
If I ask "what does that mean?", explain the slang in simple words.
"""

history = [{"role": "system", "content": SYSTEM_PROMPT}]

print("Chat started. Type 'exit' to stop.\n")

while True:
    user_text = input("You: ")
    if user_text.lower() == "exit":
        break

    history.append({"role": "user", "content": user_text})
    reply = ollama.chat(model="llama3.2", messages=history)
    answer = reply["message"]["content"]

    print("Agent:", answer, "\n")
    history.append({"role": "assistant", "content": answer})