import random
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Найди пару")
root.geometry("325x480")

cards = [1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8]
random.shuffle(cards)

opened = [False]*16
can_click = [True]

selected = []
buttons = []

moves = [0]

index = 0

for i in range(4):
    for j in range(4):
        btn = tk.Button(
            root,
            text="🐶",
            font=("Segoe UI Emoji", 20),
            width=4,
            height=2,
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
    buttons[index].config(bg="#add8e6")
    opened[index] = True
    selected.append(index)

    if len(selected) == 2:
        can_click[0] = False

        for idx, button in enumerate(buttons):
            if not opened[idx]:
                button.config(state=tk.DISABLED)

        moves[0] += 1
        moves_label.config(text=f"Ходов: {moves[0]}")

        if cards[selected[0]] == cards[selected[1]]:
            for idx in selected:
                buttons[idx].config(bg="#90ee90")

            selected.clear()
            can_click[0] = True

            for idx, button in enumerate(buttons):
                if not opened[idx]:
                    button.config(state=tk.NORMAL)

        else:
            root.after(1000, close_cards)

        if all(opened):
            can_click[0] = False

            answer = messagebox.askyesno("Победа! 🏆",
                                         f"Вы нашли все пары!\nВам потребовалось {moves[0]} ходов"
                                         f"\nХотите сыграть снова?")

            if answer:
                reset_game()
            else:
                root.destroy()


def close_cards():

    first_index = selected[0]
    second_index = selected[1]


    buttons[first_index]["text"] = "🐶"
    buttons[first_index].config(bg="SystemButtonFace")

    buttons[second_index]["text"] = "🐶"
    buttons[second_index].config(bg="SystemButtonFace")

    opened[first_index] = False
    opened[second_index] = False

    for idx, button in enumerate(buttons):
        if not opened[idx]:
            button.config(state=tk.NORMAL)

    selected.clear()
    can_click[0] = True

def reset_game():

    random.shuffle(cards)

    opened[:] = [False] * 16
    selected.clear()
    can_click[0] = True
    moves[0] = 0

    moves_label.config(text=f"Ходов: {moves[0]}")

    for i in range(16):
        buttons[i]["text"] = "🐶"
        buttons[i].config(bg="SystemButtonFace")

new_game_btn = tk.Button(root, text="Новая игра", command=reset_game)
new_game_btn.grid(row=4, column=0, padx=4, pady=5)

moves_label = tk.Button(root, text=f"Ходов: {moves[0]}")
moves_label.grid(row=4, column=1, columnspan=3)


root.mainloop()

