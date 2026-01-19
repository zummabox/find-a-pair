import tkinter as tk

root = tk.Tk()
root.title("Найди пару")
root.geometry("400x400")


def say_hello():
    print("Привет!")

button = tk.Button(root, text="Нажми меня", command=say_hello)
button.pack()

root.mainloop()