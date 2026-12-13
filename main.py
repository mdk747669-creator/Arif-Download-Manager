import tkinter as tk

app = tk.Tk()
app.title("Arif Download Manager")
app.geometry("800x500")

title = tk.Label(
    app,
    text="ARIF DOWNLOAD MANAGER",
    font=("Arial", 22, "bold")
)
title.pack(pady=30)

label = tk.Label(
    app,
    text="Welcome to ADM",
    font=("Arial", 16)
)
label.pack(pady=20)

app.mainloop()
