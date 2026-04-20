import tkinter as tk
from tkinter import END
import datetime

RESPONSES = {
    "hello": "Hi! How can I help you?",
    "hi": "Hello! Nice to talk to you.",
    "how are you": "I am doing well. Thank you!",
    "who are you": "I am a rule-based chatbot made using Python.",
    "your name": "I am your Python chatbot.",
    "motivate me": "Keep going. Every small step helps you grow.",
    "happy": "That is great to hear!",
    "functions": "Functions are reusable blocks of code that perform a specific task.",
    "python": "Python is an easy and powerful programming language.",
    "sql": "SQL is used to store, manage, and query data in databases.",
    "thank you": "You are welcome!",
    "thanks": "Glad I could help!",
    "help": "You can ask me about Python, SQL, functions, time, date, or motivation."
}


def get_greeting():
    current_hour = datetime.datetime.now().hour

    if 5 <= current_hour < 12:
        return "Good morning! I am your chatbot."
    elif 12 <= current_hour < 17:
        return "Good afternoon! I am your chatbot."
    elif 17 <= current_hour < 20:
        return "Good evening! I am your chatbot."
    else:
        return "Good night! I am your chatbot."


def get_bot_response(user_question):
    user_question = user_question.lower().strip()

    if "time" in user_question:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}."

    if "date" in user_question:
        current_date = datetime.datetime.now().strftime("%d-%m-%Y")
        return f"Today's date is {current_date}."

    for key, value in RESPONSES.items():
        if key in user_question:
            return value

    return "Sorry, I do not understand that yet. Please try another question."


def save_chat(user_message, bot_message):
    with open("chat_history.txt", "a") as file:
        file.write(f"You: {user_message}\n")
        file.write(f"Bot: {bot_message}\n")
        file.write("-" * 40 + "\n")


def send_message():
    user_message = entry_box.get().strip()

    if user_message == "":
        return

    chat_box.insert(END, f"You: {user_message}\n")

    if user_message.lower() == "bye":
        bot_message = "Goodbye! Have a nice day."
        chat_box.insert(END, f"Bot: {bot_message}\n")
        save_chat(user_message, bot_message)
        entry_box.delete(0, END)
        return

    bot_message = get_bot_response(user_message)
    chat_box.insert(END, f"Bot: {bot_message}\n\n")
    save_chat(user_message, bot_message)

    entry_box.delete(0, END)
    chat_box.see(END)


def clear_chat():
    chat_box.delete("1.0", END)


# Main window
root = tk.Tk()
root.title("Python Chatbot")
root.geometry("550x600")
root.config(bg="#1e1e2f")

# Title
title_label = tk.Label(
    root,
    text="🤖 Python Chatbot",
    font=("Arial", 20, "bold"),
    bg="#1e1e2f",
    fg="white"
)
title_label.pack(pady=10)

# Subtitle
subtitle_label = tk.Label(
    root,
    text="Simple Rule-Based GUI Chatbot",
    font=("Arial", 11),
    bg="#1e1e2f",
    fg="#cfcfcf"
)
subtitle_label.pack(pady=5)

# Chat area
chat_box = tk.Text(
    root,
    width=60,
    height=22,
    font=("Arial", 12),
    bg="#2b2b3c",
    fg="white",
    insertbackground="white",
    wrap="word"
)
chat_box.pack(padx=15, pady=15)

# Greeting message
chat_box.insert(END, f"Bot: {get_greeting()}\n")
chat_box.insert(END, "Bot: You can ask me basic questions. Type 'bye' to stop.\n\n")

# Input frame
input_frame = tk.Frame(root, bg="#1e1e2f")
input_frame.pack(pady=10)

# Entry box
entry_box = tk.Entry(
    input_frame,
    width=32,
    font=("Arial", 14),
    bg="white",
    fg="black"
)
entry_box.grid(row=0, column=0, padx=10)

# Send button
send_button = tk.Button(
    input_frame,
    text="Send",
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    width=10,
    command=send_message
)
send_button.grid(row=0, column=1, padx=5)

# Clear button
clear_button = tk.Button(
    root,
    text="Clear Chat",
    font=("Arial", 12, "bold"),
    bg="#e74c3c",
    fg="white",
    width=15,
    command=clear_chat
)
clear_button.pack(pady=10)

root.mainloop()