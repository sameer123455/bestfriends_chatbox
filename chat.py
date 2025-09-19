import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import winsound

# --- User Setup ---
users = {
    "Sameer": {"password": "123", "avatar": "🧑‍💼"},
    "Dawood": {"password": "456", "avatar": "🧑"}
}

# --- Login Window ---
def show_login():
    global login_window, username_entry, password_entry
    login_window = tk.Tk()
    login_window.title("Login to Chat")
    login_window.geometry("300x200")
    login_window.configure(bg="#fff8e1")

    tk.Label(login_window, text="Username", bg="#fff8e1").pack(pady=5)
    username_entry = tk.Entry(login_window)
    username_entry.pack()

    tk.Label(login_window, text="Password", bg="#fff8e1").pack(pady=5)
    password_entry = tk.Entry(login_window, show="*")
    password_entry.pack()

    tk.Button(login_window, text="Login", command=login, bg="#0d47a1", fg="white").pack(pady=10)

def login():
    username = username_entry.get()
    password = password_entry.get()
    user = users.get(username)
    if user and user["password"] == password:
        login_window.destroy()
        open_chat(username, user["avatar"])
    else:
        messagebox.showerror("Login Failed", "Invalid username or password")

# --- Chat Window ---
def open_chat(current_user, avatar_icon):
    root = tk.Tk()
    root.title(f"{current_user}'s Chat Room")
    root.geometry("700x600")
    root.configure(bg="#e8f5e9")

    chat_frame = tk.Frame(root, bg="#ffffff", bd=2, relief=tk.GROOVE)
    chat_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

    canvas = tk.Canvas(chat_frame, bg="#ffffff")
    scrollbar = tk.Scrollbar(chat_frame, command=canvas.yview)
    inner_frame = tk.Frame(canvas, bg="#ffffff")

    inner_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=inner_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    chat_history = []

    def timestamp():
        return datetime.now().strftime("%H:%M")

    def play_sound():
        winsound.Beep(800, 150)

    def add_message(sender, text, side, avatar):
        bubble = tk.Frame(inner_frame, bg="#dcf8c6" if sender == current_user else "#f1f0f0", padx=10, pady=5)
        tk.Label(bubble, text=f"{avatar} {text}", font=("Arial", 12), bg=bubble["bg"], wraplength=400, justify=tk.LEFT).pack(anchor="w")
        tk.Label(bubble, text=f"{sender} • {timestamp()}", font=("Arial", 8), bg=bubble["bg"], fg="gray").pack(anchor="e")
        bubble.pack(anchor=side, pady=5, padx=10, fill=tk.X)
        canvas.update_idletasks()
        canvas.yview_moveto(1.0)
        chat_history.append(f"[{timestamp()}] {sender}: {text}")
        play_sound()

    def send_message():
        msg = entry.get()
        if msg:
            add_message(current_user, msg, "w", avatar_icon)
            entry.delete(0, tk.END)

    def send_emoji(emoji):
        add_message(current_user, emoji, "w", avatar_icon)

    def logout():
        root.destroy()
        show_login()

    # Input area
    input_frame = tk.Frame(root, bg="#e8f5e9")
    input_frame.pack(pady=5)
    tk.Label(input_frame, text=f"{avatar_icon} {current_user}", font=("Arial", 12, "bold"), bg="#e8f5e9").pack(side=tk.LEFT)
    entry = tk.Entry(input_frame, width=40)
    entry.pack(side=tk.LEFT, padx=5)
    tk.Button(input_frame, text="Send", command=send_message, bg="#0d47a1", fg="white").pack(side=tk.LEFT)

    # Emoji bar
    emoji_frame = tk.Frame(root, bg="#e8f5e9")
    emoji_frame.pack(pady=10)
    tk.Label(emoji_frame, text="Quick Emojis:", font=("Arial", 11), bg="#e8f5e9").pack(side=tk.LEFT)
    for emoji in ["😊", "😂", "👍", "❤️"]:
        tk.Button(emoji_frame, text=emoji, command=lambda e=emoji: send_emoji(e)).pack(side=tk.LEFT, padx=2)

    # Logout button
    tk.Button(root, text="🚪 Logout", command=logout, bg="#bf360c", fg="white", font=("Arial", 11)).pack(pady=10)

    root.mainloop()

# Start the app
show_login()
