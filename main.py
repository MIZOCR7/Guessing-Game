import random
import tkinter as tk

root = tk.Tk(screenName="Guessing Game")
label = tk.Label(root, text="Welcome to Guessing Game").grid(row=0, column=0)

LOWER_LIMIT_ENTRY = tk.Label(root, text="Lower Limit:").grid(row=1, column=0)
UPPER_LIMIT_ENTRY = tk.Label(root, text="Upper Limit:").grid(row=2, column=0)

entry1 = tk.Entry(root)
entry2 = tk.Entry(root)
entry1.grid(row=1, column=1)
entry2.grid(row=2, column=1)

user_label = tk.Label(root, text="Your Guess:").grid(row=3, column=0)
user_entry = tk.Entry(root)
user_entry.grid(row=3, column=1)

hint_label = tk.Label(root, text="")
hint_label.grid(row=6, column=0)

def setup_game():
    try:   
        LOWER_LIMIT = int(entry1.get())
        UPPER_LIMIT = int(entry2.get())
    except ValueError:
        for widget in root.winfo_children():
            widget.destroy()

        Error_message = tk.Label(root, text="Please enter a number")
        Error_message.grid(row=0, column=0)
        return

    global secret_number
    secret_number = random.randint(LOWER_LIMIT, UPPER_LIMIT)
    print(secret_number) # I will delete this after finishing. Do not forget it bitch :)

    global counter, NO_of_trails
    counter = 0
    NO_of_trails = 3


def start_game():
    global counter
    counter+=1

   
    try:
        user_guess = int(user_entry.get())
    except ValueError:
        for widget in root.winfo_children():
            widget.destroy()
        Error_message = tk.Label(root, text="Please enter a number")
        Error_message.grid(row=0, column=0)
        return
    if user_guess == secret_number:
        for widget in root.winfo_children():
            widget.destroy()
        tk.Label(root, text="You win").grid(row=0, column=0)

    elif user_guess < secret_number:
        hint_label.config(text="You are near just few steps up.")
    elif user_guess > secret_number:
        hint_label.config(text="You are close just few steps down.")

    if counter == NO_of_trails and user_guess != secret_number:
        for widget in root.winfo_children():
            widget.destroy()
        tk.Label(root, text="\nYou lost, you passed valid trails.").grid(row=0, column=0)
        tk.Label(root, text=f"Secret number was: {secret_number}").grid(row=1, column=0)



button = tk.Button(root, text="Start Guessing", width=15, height=1, command=setup_game).grid(row=4, column=0)
submit_button = tk.Button(root, text="Submit", width=15, height=1, command=start_game).grid(row=5, column=0)




root.mainloop()