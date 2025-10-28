
import tkinter as tk
import random

def determine_winner(player_choice, computer_choice):
    if player_choice == computer_choice:
        return "It's a tie!"
    elif (player_choice == 'rock' and computer_choice == 'scissors') or \
         (player_choice == 'paper' and computer_choice == 'rock') or \
         (player_choice == 'scissors' and computer_choice == 'paper'):
        return "You win!"
    else:
        return "You lose!"

def player_choice(choice):
    computer_choices = ['rock', 'paper', 'scissors']
    computer_choice = random.choice(computer_choices)
    
    result = determine_winner(choice, computer_choice)
    
    player_label.config(text=f'You chose: {choice}')
    computer_label.config(text=f'Computer chose: {computer_choice}')
    result_label.config(text=result)
root = tk.Tk()
root.title("Rock Paper Scissors")

player_label = tk.Label(root, text="Make your choice:", font=('Helvetica', 12))
player_label.pack(pady=10)
computer_label = tk.Label(root, text="", font=('Helvetica', 12))
computer_label.pack(pady=10)
result_label = tk.Label(root, text="", font=('Helvetica', 14, 'bold'))
result_label.pack(pady=20)
button_rock = tk.Button(root, text="Rock", width=20, command=lambda: player_choice('rock'))
button_rock.pack(pady=5)
button_paper = tk.Button(root, text="Paper", width=20, command=lambda: player_choice('paper'))
button_paper.pack(pady=5)
button_scissors = tk.Button(root, text="Scissors", width=20, command=lambda: player_choice('scissors'))
button_scissors.pack(pady=5)
root.mainloop()
