import tkinter as tk

root = tk.Tk()
root.title("Python Calculator")
root.geometry("300x400")
root.resizable(False, False)

display = tk.Entry(
    root,
    font=("Arial", 20),
    borderwidth=5,
    relief="ridge",
    justify="right"
)
display.pack(fill="x", padx=10, pady=10)

root.mainloop()
