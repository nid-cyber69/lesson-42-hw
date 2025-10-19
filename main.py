import tkinter as tk
import random

# --- Game Logic ---
choices = ["Rock", "Paper", "Scissors"]

def play(player_choice):
    computer_choice = random.choice(choices)
    result = ""

    if player_choice == computer_choice:
        result = "It's a Draw!"
    elif (player_choice == "Rock" and computer_choice == "Scissors") or \
         (player_choice == "Paper" and computer_choice == "Rock") or \
         (player_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win!"
    else:
        result = "You Lose!"

    label_result.config(text=f"Computer chose: {computer_choice}\n{result}")

# --- GUI Setup ---
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("500x350")
root.resizable(False, False)
root.config(bg="#f2f2f2")

title = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 18, "bold"), bg="#f2f2f2")
title.pack(pady=15)

# Buttons for player choices
frame_buttons = tk.Frame(root, bg="#f2f2f2")
frame_buttons.pack(pady=10)

btn_rock = tk.Button(frame_buttons, text="🪨 Rock", width=10, font=("Arial", 14), command=lambda: play("Rock"))
btn_rock.grid(row=0, column=0, padx=10)

btn_paper = tk.Button(frame_buttons, text="📄 Paper", width=10, font=("Arial", 14), command=lambda: play("Paper"))
btn_paper.grid(row=0, column=1, padx=10)

btn_scissors = tk.Button(frame_buttons, text="✂️ Scissors", width=10, font=("Arial", 14), command=lambda: play("Scissors"))
btn_scissors.grid(row=0, column=2, padx=10)

# Label to show results
label_result = tk.Label(root, text="", font=("Arial", 14), bg="#f2f2f2", fg="#333")
label_result.pack(pady=20)

# Reset button
def reset():
    label_result.config(text="")

btn_reset = tk.Button(root, text="Reset", font=("Arial", 12), bg="#e0e0e0", command=reset)
btn_reset.pack(pady=10)

root.mainloop()