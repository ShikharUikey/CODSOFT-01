import customtkinter as ctk
from datetime import datetime
import random

# ----------------------------
# Theme & Configuration
# ----------------------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Spider-Man Theme Colors
BG_COLOR = "#0B0C10"          # Dark background
BOT_COLOR = "#1f3a5e"         # Spidey Blue
USER_COLOR = "#a62626"        # Spidey Red
TEXT_COLOR = "#FFFFFF"

# ----------------------------
# Bot Brain (Spider-Man Persona)
# ----------------------------
class SpideyBrain:
    def __init__(self):
        self.jokes = [
            "Why did Spider-Man cross the road? To get to the Daily Bugle!",
            "What's Peter Parker's favorite month? Web-ruary!",
            "What do you get when you cross Spider-Man with an ear of corn? A cob-web!",
            "How does Spider-Man communicate? On the World Wide Web!"
        ]
        
        self.quotes = [
            "With great power, comes great responsibility.",
            "No matter what I do, no matter how hard I try, the ones I love will always be the ones who pay.",
            "I'm your friendly neighborhood Spider-Man!",
            "Not everyone is meant to make a difference. But for me, the choice to lead an ordinary life is no longer an option.",
            "Anyone can win a fight when the odds are easy! It's when the going's tough, when there seems to be no chance, that's when it counts!"
        ]

    def get_response(self, message):
        msg = message.lower()

        if any(word in msg for word in ["hi", "hello", "hey", "sup"]):
            return random.choice([
                "Hey there! Your friendly neighborhood Spider-Man here!",
                "*Thwip* Hey! What's up in New York today?",
                "Sup! Just swinging by. How can I help?"
            ])
            
        elif "your name" in msg or "who are you" in msg:
            return "I'm Peter... I mean, I'm Spider-Man! Shhh, keep it a secret."
            
        elif "bye" in msg or "see you" in msg:
            return "Catch ya later! *swings away on a web*"
            
        elif "time" in msg:
            return f"My Spidey-Sense says it's {datetime.now().strftime('%I:%M %p')}. Time to stop some crime!"
            
        elif "date" in msg:
            return f"Today is {datetime.now().strftime('%d-%m-%Y')}. A perfect day to save the city."
            
        elif "joke" in msg or "funny" in msg:
            return random.choice(self.jokes)
            
        elif "motivate" in msg or "quote" in msg or "sad" in msg:
            return random.choice(self.quotes)
            
        elif "web" in msg or "shoot" in msg:
            return "*THWIP!* *THWIP!* Gotcha!"
            
        elif "villain" in msg or "goblin" in msg or "doc ock" in msg:
            return "Don't mention them! My Spidey-Sense is tingling just thinking about those guys."
            
        elif "avengers" in msg or "stark" in msg or "iron man" in msg:
            return "Mr. Stark is the best! I'm totally an Avenger now... well, almost."
            
        elif "help" in msg:
            return "Need some Spidey assistance? Try saying:\n- hi\n- tell me a joke\n- motivate me\n- shoot a web\n- what time is it?"
            
        else:
            return random.choice([
                "My Spidey-Sense is tingling, but I have no idea what you just said.",
                "Uh... I'm a bit tied up right now. Can you rephrase that?",
                "Did J. Jonah Jameson tell you to say that? I don't get it."
            ])

# ----------------------------
# Application UI
# ----------------------------
class SpideyChatApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Spider-Bot AI")
        self.geometry("600x700")
        self.configure(fg_color=BG_COLOR)
        
        self.brain = SpideyBrain()

        # Layout Setup
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # 1. Chat Area (Scrollable Frame)
        self.chat_frame = ctk.CTkScrollableFrame(
            self, 
            fg_color="transparent",
            scrollbar_button_color="#333333",
            scrollbar_button_hover_color="#555555"
        )
        self.chat_frame.grid(row=0, column=0, padx=15, pady=(15, 5), sticky="nsew")
        self.chat_frame.grid_columnconfigure(0, weight=1)

        # 2. Input Area
        self.input_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.input_frame.grid(row=1, column=0, padx=15, pady=(5, 15), sticky="ew")
        self.input_frame.grid_columnconfigure(0, weight=1)

        self.message_entry = ctk.CTkEntry(
            self.input_frame, 
            placeholder_text="Type a message...",
            height=45,
            corner_radius=20,
            font=("Helvetica", 14),
            fg_color="#1A1A1A",
            border_color="#333333"
        )
        self.message_entry.grid(row=0, column=0, padx=(0, 10), sticky="ew")
        self.message_entry.bind("<Return>", lambda event: self.send_message())

        self.send_btn = ctk.CTkButton(
            self.input_frame, 
            text="Send", 
            width=80, 
            height=45,
            corner_radius=20,
            font=("Helvetica", 14, "bold"),
            fg_color=USER_COLOR,
            hover_color="#7A1A1A",
            command=self.send_message
        )
        self.send_btn.grid(row=0, column=1)
        
        self.clear_btn = ctk.CTkButton(
            self.input_frame, 
            text="Clear", 
            width=80, 
            height=45,
            corner_radius=20,
            font=("Helvetica", 14, "bold"),
            fg_color="#333333",
            hover_color="#111111",
            command=self.clear_chat
        )
        self.clear_btn.grid(row=0, column=2, padx=(10, 0))

        # Initialize with a greeting
        self.add_message("Spider-Bot", "Hey! I'm Spider-Bot. What's the situation?", BOT_COLOR, "w")

    def add_message(self, sender, text, color, alignment):
        # Container for the message to handle alignment
        msg_container = ctk.CTkFrame(self.chat_frame, fg_color="transparent")
        msg_container.grid(column=0, sticky="ew", pady=5)
        msg_container.grid_columnconfigure(0, weight=1)

        # Message Bubble
        bubble = ctk.CTkFrame(msg_container, fg_color=color, corner_radius=15)
        
        # Position left or right depending on sender
        if alignment == "e":
            bubble.grid(row=0, column=0, sticky="e", padx=(50, 5))
        else:
            bubble.grid(row=0, column=0, sticky="w", padx=(5, 50))

        # Sender Name (Tiny text above message)
        sender_label = ctk.CTkLabel(
            bubble, 
            text=sender, 
            font=("Helvetica", 10, "bold"), 
            text_color="#BBBBBB"
        )
        sender_label.pack(anchor="w" if alignment == "w" else "e", padx=12, pady=(5, 0))

        # Message Text
        msg_label = ctk.CTkLabel(
            bubble, 
            text=text, 
            font=("Helvetica", 14), 
            text_color=TEXT_COLOR,
            wraplength=400,
            justify="left" if alignment == "w" else "right"
        )
        msg_label.pack(anchor="w" if alignment == "w" else "e", padx=12, pady=(0, 10))
        
        # Scroll to bottom
        self.chat_frame._parent_canvas.yview_moveto(1.0)

    def send_message(self):
        user_msg = self.message_entry.get().strip()
        if not user_msg:
            return

        # 1. Show User Message
        self.add_message("You", user_msg, USER_COLOR, "e")
        self.message_entry.delete(0, 'end')

        # 2. Get and Show Bot Response (with a slight delay for realism)
        bot_reply = self.brain.get_response(user_msg)
        self.after(500, lambda: self.add_message("Spider-Bot", bot_reply, BOT_COLOR, "w"))

    def clear_chat(self):
        for widget in self.chat_frame.winfo_children():
            widget.destroy()
        self.add_message("Spider-Bot", "Memory wiped! Let's start fresh. *Thwip*", BOT_COLOR, "w")

if __name__ == "__main__":
    app = SpideyChatApp()
    app.mainloop()