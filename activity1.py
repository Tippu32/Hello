import tkinter as tk

def show_custom_message():
    popup = tk.Toplevel(root)
    popup.title("Umrah Mubarak")
    popup.geometry("360x220")
    popup.configure(bg="#0F2A44")
    popup.resizable(False, False)

    # Make popup modal
    popup.transient(root)
    popup.grab_set()

    heading = tk.Label(
        popup,
        text="🌙 Umrah Mubarak 🌙",
        font=("Arial", 18, "bold"),
        fg="#FFD700",
        bg="#0F2A44"
    )
    heading.pack(pady=20)

    message = tk.Label(
        popup,
        text="May Allah accept your Umrah\nand bless you with peace,\nhealth, and prosperity.",
        font=("Arial", 11),
        fg="white",
        bg="#0F2A44",
        justify="center"
    )
    message.pack(pady=10)

    close_btn = tk.Button(
        popup,
        text="Ameen 🤲",
        font=("Arial", 11, "bold"),
        bg="#2E8B57",
        fg="white",
        padx=20,
        pady=6,
        command=popup.destroy
    )
    close_btn.pack(pady=20)

root = tk.Tk()
root.title("Greeting App")
root.geometry("300x160")

btn = tk.Button(
    root,
    text="Click Me",
    command=show_custom_message,
    font=("Arial", 12, "bold"),
    bg="#4682B4",
    fg="white",
    padx=20,
    pady=10
)

btn.pack(expand=True)
root.mainloop()