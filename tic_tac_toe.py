import tkinter as tk

root = tk.Tk()
root.title("Tic Tac Toe")

player = "X"
buttons = []

def play(i):
    global player

    if buttons[i]["text"] == "":
        buttons[i]["text"] = player
        player = "O" if player == "X" else "X"

for i in range(9):
    b = tk.Button(
        root,
        text="",
        font=("Arial",25),
        width=4,
        height=2,
        command=lambda i=i: play(i)
    )
    b.grid(row=i//3, column=i%3)
    buttons.append(b)

root.mainloop()
