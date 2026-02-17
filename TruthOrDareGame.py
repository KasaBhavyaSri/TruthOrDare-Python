import tkinter as tk
import random
class TruthOrDareGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Truth or Dare")
        self.root.geometry("400x300")
        self.truths = [
            "What is your biggest fear?",
            "Who was your first crush?",
            "What is a secret you’ve never told anyone?"
        ]
        self.dares = [
            "Do 10 jumping jacks!",
            "Sing a song loudly!",
            "Dance for 30 seconds!"
        ]
        self.display_label = tk.Label(root, text="Choose Truth or Dare!", 
                                      font=("Arial", 14), wraplength=350, justify="center")
        self.display_label.pack(pady=40)
        button_frame = tk.Frame(root)
        button_frame.pack(pady=20)
        truth_button = tk.Button(button_frame, text="Truth", width=10, command=self.show_truth)
        dare_button = tk.Button(button_frame, text="Dare", width=10, command=self.show_dare)
        next_button = tk.Button(button_frame, text="Next", width=10, command=self.reset)
        truth_button.grid(row=0, column=0, padx=10)
        dare_button.grid(row=0, column=1, padx=10)
        next_button.grid(row=0, column=2, padx=10)
    def show_truth(self):
        self.display_label.config(text=random.choice(self.truths))
    def show_dare(self):
        self.display_label.config(text=random.choice(self.dares))
    def reset(self):
        self.display_label.config(text="Choose Truth or Dare!")
if __name__ == "__main__":
    root = tk.Tk()
    game = TruthOrDareGame(root)
    root.mainloop()