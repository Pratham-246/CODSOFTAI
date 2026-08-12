import tkinter as tk
from tkinter import scrolledtext

# Function to generate chatbot response
def get_response(user_input):
    user_input = user_input.lower()
    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you?"
    elif "how are you" in user_input:
        return "I am fine. Thanks for asking!"
    elif "your name" in user_input:
        return "I am a simple rule-based chatbot."
    elif "help" in user_input:
        return "You can ask me about my name, how I am, or say goodbye."
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a nice day."
    else:
        return "Sorry, I don't understand that."

# Function to send message
def send_message(event=None):
    user_message = entry.get().strip()
    if user_message == "":
        return
    
    # Display user message
    chat_area.insert(tk.END, "You: " + user_message + "\n")
    
    # Generate and display bot response
    response = get_response(user_message)
    chat_area.insert(tk.END, "Bot: " + response + "\n\n")
    
    # Clear entry field and scroll to bottom
    entry.delete(0, tk.END)
    chat_area.yview(tk.END)

# GUI setup
window = tk.Tk()
window.title("Rule-Based Chatbot")
window.geometry("500x500")

chat_area = scrolledtext.ScrolledText(window, wrap=tk.WORD, font=("Arial", 12))
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

entry = tk.Entry(window, font=("Arial", 12))
entry.pack(padx=10, pady=5, fill=tk.X)

# Bind Enter key to send message
entry.bind("<Return>", send_message)

send_button = tk.Button(window, text="Send", font=("Arial", 12), command=send_message)
send_button.pack(pady=5)

window.mainloop()