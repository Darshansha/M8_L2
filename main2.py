import tkinter as tk

window = tk.Tk()
window.title("Background Colour Changer")
window.geometry("400x400")

def red():
    window["bg"] = "red"

def green():
    window["bg"] = "green"

def blue():
    window["bg"] = "blue"

tk.Button(window, text="red", command=red).pack(pady=5)
tk.Button(window, text="green", command=green).pack(pady=5)
tk.Button(window, text="blue", command=blue).pack(pady=5)

window.mainloop()