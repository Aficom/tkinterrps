import tkinter as tk
import random
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x300")
root.config(bg="lightblue")
items = ["Rock", "Paper", "Scissors"]
result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=10)
point_label = tk.Label(root, text="Your points: 0", font=("Arial", 12))
point_label.pack()
bot_point_label = tk.Label(root, text="Bot's points: 0", font=("Arial", 12))
bot_point_label.pack()
point = 0
bot_point = 0
image = tk.PhotoImage(file="win.png")
def win_screen(who:str):
    if who == "You":
        win_window = tk.Toplevel(root)
        win_window.title("You Win!")
        win_window.geometry("300x200")
        win_window.config(bg="lightgreen")
        win_label = tk.Label(win_window, text=f"Congratulations! {who} won the game!", font=("Arial", 14), bg="lightgreen")
        win_label.pack(pady=20)
        image_label = tk.Label(win_window, image=image)
        image_label.pack(pady=10)
        win_window.mainloop()
    else:
        lose_window = tk.Toplevel(root)
        lose_window.title("You Lose!")
        lose_window.geometry("300x200")
        lose_window.config(bg="lightcoral")
        lose_label = tk.Label(lose_window, text=f"Sorry! {who} won the game!", font=("Arial", 14), bg="lightcoral")
        lose_label.pack(pady=20)
        lose_window.mainloop()
def button_callback(choice : str):
    global point, bot_point
    bot_choice = random.choice(items)
    if choice == bot_choice:
        result_label.config(text="It's a tie! Both chose " + choice)
    elif (choice == "Rock" and bot_choice == "Scissors") or (choice == "Paper" and bot_choice == "Rock") or (choice == "Scissors" and bot_choice == "Paper"):
        result_label.config(text="You win! " + choice + " beats " + bot_choice)
        point += 1
    else:
        bot_point += 1
        result_label.config(text="You lose! " + bot_choice + " beats " + choice) 
    point_label.config(text=f"Your points: {point}")
    bot_point_label.config(text=f"Bot's points: {bot_point}")
    if point >= 10:
        win_screen(who="You")
        point = 0
        bot_point = 0
        point_label.config(text=f"Your points: {point}")
        bot_point_label.config(text=f"Bot's points: {bot_point}")
    elif bot_point >= 10:
        win_screen(who="Bot")
        point = 0
        bot_point = 0
        point_label.config(text=f"Your points: {point}")
        bot_point_label.config(text=f"Bot's points: {bot_point}")
rock_button = tk.Button(root, text="Rock", command=lambda: button_callback("Rock"), bg="lime", fg="black")
paper_button = tk.Button(root, text="Paper", command=lambda: button_callback("Paper"), bg="lime", fg="black")
scissors_button = tk.Button(root, text="Scissors", command=lambda: button_callback("Scissors"), bg="lime", fg="black")
rock_button.pack(pady=10)
paper_button.pack(pady=10)
scissors_button.pack(pady=10)
root.mainloop()