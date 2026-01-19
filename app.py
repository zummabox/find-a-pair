import random
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Найди пару")
root.geometry("250x265")

cards = [1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8]
random.shuffle(cards)

opened = [False]*16
can_click = [True]

selected = []
buttons = []

index = 0

for i in range(4):
    for j in range(4):
        btn = tk.Button(
            root,
            text="[ ]",
            width=6,
            height=3,
            command=lambda idx=index: click_card(idx),
        )
        btn.grid(row=i, column=j, padx=5, pady=5)
        buttons.append(btn)
        index += 1

def click_card(index):

    if not can_click[0]:
        return

    if opened[index]:
        return

    buttons[index]["text"] = cards[index]
    opened[index] = True
    selected.append(index)

    if len(selected) == 2:
        can_click[0] = False

        if cards[selected[0]] == cards[selected[1]]:
            selected.clear()
            can_click[0] = True

        else:
            root.after(1000, close_cards)

        if all(opened):
            can_click[0] = False

            answer = messagebox.askyesno(
                "Конец игры",
                "Победа!\nНачать новую игру?"
            )
            if answer:
                reset_game()
            else:
                root.destroy()


def close_cards():

    first_index = selected[0]
    second_index = selected[1]


    buttons[first_index]["text"] = "[ ]"
    buttons[second_index]["text"] = "[ ]"

    opened[first_index] = False
    opened[second_index] = False

    selected.clear()
    can_click[0] = True

def reset_game():

    random.shuffle(cards)

    opened[:] = [False] * 16
    selected.clear()
    can_click[0] = True

    for i in range(16):
        buttons[i]["text"] = "[ ]"


root.mainloop()

