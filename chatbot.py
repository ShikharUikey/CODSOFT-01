import tkinter as tk
from datetime import datetime
import random

# ----------------------------
# Data
# ----------------------------

jokes = [
    "Nhi yrr mera mn nhi h.",
    "Kya aap bhoot pret aur bhatakti aatmao me vishwas rakhte hain?",
    "Modi Modi Modi Modi!"
]

quotes = [
    "Manzil ko bhula kar jiya to kya jeeya.",
    "IAS ki padhai choooooorrrr doooooo.",
    "Chain se sona hai to jaag jaiye.",
    "25 din me paisa double."
]

# ----------------------------
# Bot Brain
# ----------------------------

def get_bot_response(message):

    message = message.lower()

    if "hi" in message or "hello" in message:
        return "Ayo Friendy Friendy! How's doin?"

    elif "your name" in message:
        return "It's CodBot."

    elif "bye" in message:
        return "See you another day."

    elif "time" in message:
        return datetime.now().strftime("%H:%M:%S")

    elif "date" in message:
        return datetime.now().strftime("%d-%m-%Y")

    elif "joke" in message:
        return random.choice(jokes)

    elif "python" in message:
        return "Python is a high-level programming language."

    elif "ai" in message:
        return "AI enables machines to simulate human intelligence."

    elif "motivate" in message:
        return random.choice(quotes)

    elif "thank" in message:
        return "You're welcome!"

    elif "do maths" in message:
        return "I don't like maths."
    
    elif "good morning" in message:
        return "shhh lemme sleep."
    
    elif 'good night' in message:
        return "what's GOOD in it ?"

    elif "help" in message:
        return """
Available Commands:

- hi
- hello
- your name
- time
- date
- joke
- motivate me
- python
- ai
- thank you
- do maths
- help
- bye
"""

    else:
        return "menn, I don't understand that."


# ----------------------------
# Functions
# ----------------------------

def send_message():

    message = message_entry.get()

    if message.strip() == "":
        return

    chat_area.insert(
        tk.END,
        f"You: {message}\n"
    )

    bot_response = get_bot_response(message)

    chat_area.insert(
        tk.END,
        f"CodBot: {bot_response}\n\n"
    )

    message_entry.delete(0, tk.END)

    message_entry.focus()

    chat_area.see(tk.END)


def enter_pressed(event):
    send_message()


def clear_chat():

    chat_area.delete(1.0, tk.END)

    chat_area.insert(
        tk.END,
        "CodBot: Chat cleared.\n\n"
    )


# ----------------------------
# Main Window
# ----------------------------

root = tk.Tk()

root.title("CodBot - Rule Based Chatbot")
root.geometry("700x550")
root.configure(bg="#1e1e1e")

# ----------------------------
# Chat Frame
# ----------------------------

chat_frame = tk.Frame(
    root,
    bg="#1e1e1e"
)

chat_frame.pack(
    padx=10,
    pady=10,
    fill=tk.BOTH,
    expand=True
)

# Scrollbar

scrollbar = tk.Scrollbar(chat_frame)

scrollbar.pack(
    side=tk.RIGHT,
    fill=tk.Y
)

# Chat Area

chat_area = tk.Text(
    chat_frame,
    bg="#252526",
    fg="white",
    insertbackground="white",
    font=("Helvetica", 10),
    wrap="word",
    yscrollcommand=scrollbar.set
)

chat_area.pack(
    side=tk.LEFT,
    fill=tk.BOTH,
    expand=True
)

scrollbar.config(
    command=chat_area.yview
)

# Welcome Message

chat_area.insert(
    tk.END,
    "CodBot: Welcome! I am CodBot.\nType 'help' to see available commands.\n\n"
)

# ----------------------------
# Input Frame
# ----------------------------

input_frame = tk.Frame(
    root,
    bg="#1e1e1e"
)

input_frame.pack(
    fill=tk.X,
    padx=10,
    pady=10
)

# Entry Box

message_entry = tk.Entry(
    input_frame,
    width=50,
    bg="#3c3c3c",
    fg="white",
    insertbackground="white",
    font=("Helvetica", 10)
)

message_entry.pack(
    side=tk.LEFT,
    padx=5
)

message_entry.focus()

# Send Button

send_button = tk.Button(
    input_frame,
    text="Send",
    command=send_message,
    bg="#0e639c",
    fg="black",
    font=("rubintek", 10, "bold")
)

send_button.pack(
    side=tk.LEFT,
    padx=5
)

# Clear Button

clear_button = tk.Button(
    input_frame,
    text="Clear",
    command=clear_chat,
    bg="#c0392b",
    fg="black",
    font=("rubintek", 10, "bold")
)

clear_button.pack(
    side=tk.LEFT,
    padx=5
)

# Enter Key Support

message_entry.bind(
    "<Return>",
    enter_pressed
)

# ----------------------------
# Run App
# ----------------------------

root.mainloop()