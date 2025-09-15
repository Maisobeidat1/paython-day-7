Ticket #801 (optional) — GUI Freezes on Slow API

import tkinter as tk
import requests
import threading
def get_weather():
    city = entry.get()
    def fetch():
        try:
            response = requests.get(f"https://example.com/weather/{city}")
            data = response.text
        except Exception as e:
            data = f"Error: {e}"
        label.after(0, lambda: label.config(text=data))
    threading.Thread(target=fetch, daemon=True).start()
root = tk.Tk()
entry = tk.Entry(root)
entry.pack()
button = tk.Button(root, text="Get Weather", command=get_weather)
button.pack()
label = tk.Label(root, text="")
label.pack()
root.mainloop()
