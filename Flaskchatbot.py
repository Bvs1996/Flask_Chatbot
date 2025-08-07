from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

responses = {
    "hello": "Hello! How are you?",
    "how are you": "I'm fine, what about you?",
    "i need a help": "Yes, what kind of help do you want?",
    "contact": "You can contact us at krish@gmail.com",
    "no response": "Sorry for that, let me check",
    "thanks": "Thanks, have a nice day!",
    "default": "I'm not sure, please refer to contact",
    "bye": "Goodbye, see you later!"
}

@app.route("/")
def home():
    return render_template_string("""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Chatbot Demo</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    max-width: 600px;
                    margin: 0 auto;
                    padding: 20px;
                }
                #chatbox {
                    height: 300px;
                    border: 1px solid #ccc;
                    padding: 10px;
                    overflow-y: scroll;
                    margin-bottom: 10px;
                }
                #message {
                    width: 70%;
                    padding: 8px;
                }
                button {
                    padding: 8px 15px;
                    background-color: #4CAF50;
                    color: white;
                    border: none;
                    cursor: pointer;
                }
                .user-message {
                    color: blue;
                    margin: 5px 0;
                }
                .bot-message {
                    color: green;
                    margin: 5px 0;
                }
            </style>
        </head>
        <body>
            <h1>Chatbot Demo</h1>
            <div id="chatbox"></div>
            <input id="message" placeholder="Type a message..." autocomplete="off">
            <button onclick="sendMessage()">Send</button>
            
            <script>
                function sendMessage() {
                    const messageInput = document.getElementById("message");
                    const message = messageInput.value.trim();
                    
                    if (message === "") return;
                    
                    // Display user message
                    displayMessage("You: " + message, "user-message");
                    messageInput.value = "";
                    
                    fetch("/chat", {
                        method: "POST",
                        headers: {"Content-Type": "application/json"},
                        body: JSON.stringify({"message": message})
                    })
                    .then(response => response.json())
                    .then(data => {
                        // Display bot response
                        displayMessage("Bot: " + data.response, "bot-message");
                    })
                    .catch(error => {
                        displayMessage("Bot: Sorry, something went wrong", "bot-message");
                    });
                }
                
                function displayMessage(message, className) {
                    const chatbox = document.getElementById("chatbox");
                    const messageElement = document.createElement("div");
                    messageElement.className = className;
                    messageElement.textContent = message;
                    chatbox.appendChild(messageElement);
                    chatbox.scrollTop = chatbox.scrollHeight;
                }
                
                // Allow sending message with Enter key
                document.getElementById("message").addEventListener("keyup", function(event) {
                    if (event.key === "Enter") {
                        sendMessage();
                    }
                });
            </script>
        </body>
        </html>
    """)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    message = data.get("message", "").lower()

    if any(word in message for word in ["hi", "hello", "hey"]):
        return jsonify({"response": responses["hello"]})
    elif any(word in message for word in ["how are you", "how you doing"]):
        return jsonify({"response": responses["how are you"]})
    elif any(word in message for word in ["help", "need help", "support"]):
        return jsonify({"response": responses["i need a help"]})
    elif any(word in message for word in ["contact", "email", "mail"]):
        return jsonify({"response": responses["contact"]})
    elif any(word in message for word in ["thanks", "thank you"]):
        return jsonify({"response": responses["thanks"]})
    elif any(word in message for word in ["bye", "goodbye"]):
        return jsonify({"response": responses["bye"]})
    else:
        return jsonify({"response": responses["default"]})

if __name__ == "__main__":
    app.run(debug=True)