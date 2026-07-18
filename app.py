import random
from datetime import datetime
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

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
            
        elif "great power" in msg or "responsibilit" in msg:
            return "uncle ben/ aunt may said it "
            
        elif "web" in msg or "shoot" in msg:
            return "*THWIP!* *THWIP!* Gotcha!"
            
        elif "villain" in msg or "goblin" in msg or "doc ock" in msg:
            return "Don't mention them! My Spidey-Sense is tingling just thinking about those guys."
            
        elif "avengers" in msg or "stark" in msg or "iron man" in msg:
            return "Mr. Stark is the best! I'm totally an Avenger now... well, almost."
            
        elif "help" in msg:
            return "Need some Spidey assistance? Try saying:<br>- hi<br>- tell me a joke<br>- motivate me<br>- shoot a web<br>- what time is it?"
            
        else:
            return random.choice([
                "My Spidey-Sense is tingling, but I have no idea what you just said.",
                "Uh... I'm a bit tied up right now. Can you rephrase that?",
                "Did J. Jonah Jameson tell you to say that? I don't get it."
            ])

brain = SpideyBrain()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get("message", "")
    if not user_message:
        return jsonify({"error": "Empty message"}), 400
    
    bot_reply = brain.get_response(user_message)
    return jsonify({"reply": bot_reply})

if __name__ == '__main__':
    app.run(debug=True, port=5001)
