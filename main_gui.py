import tkinter as tk
from tkinter import messagebox
from game_loop import GameLoop
from global_functions import clean_val

# Konfiguracja kolorów (Styl a'la Trading Platform)
BG_COLOR = "#1e1e1e"       # Ciemne tło
TEXT_COLOR = "#ffffff"     # Biały tekst
BTN_COLOR = "#3a3a3a"      # Ciemnoszare przyciski
BTN_HOVER = "#505050"      # Jaśniejszy szary przy najechaniu
ACCENT_COLOR = "#00b4d8"   # Niebieski akcent
CORRECT_COLOR = "#2dc937"  # Zielony
WRONG_COLOR = "#cc3232"    # Czerwony
FONT_MAIN = ("Consolas", 24, "bold")
FONT_BIG = ("Consolas", 40, "bold")
FONT_BTN = ("Arial", 18, "bold")

class OptiverGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Optiver 80 in 8 Trainer")
        self.root.geometry("800x600")
        self.root.configure(bg=BG_COLOR)

        self.game = GameLoop(duration_seconds=480) 
        self.game.start_game()
        
        self.input_locked = False

        self._setup_ui()
        self._refresh_question()
        self._update_timer()

        self.root.bind('<Key>', self._handle_keypress)

    def _setup_ui(self):
        top_frame = tk.Frame(self.root, bg=BG_COLOR)
        top_frame.pack(fill="x", padx=20, pady=20)

        self.lbl_score = tk.Label(top_frame, text="Score: 0", font=FONT_MAIN, bg=BG_COLOR, fg=ACCENT_COLOR)
        self.lbl_score.pack(side="left")

        self.lbl_timer = tk.Label(top_frame, text="08:00", font=FONT_MAIN, bg=BG_COLOR, fg=TEXT_COLOR)
        self.lbl_timer.pack(side="right")

        center_frame = tk.Frame(self.root, bg=BG_COLOR)
        center_frame.pack(expand=True, fill="both")

        self.lbl_question = tk.Label(center_frame, text="READY?", font=FONT_BIG, bg=BG_COLOR, fg=TEXT_COLOR)
        self.lbl_question.pack(expand=True)

        btn_frame = tk.Frame(self.root, bg=BG_COLOR)
        btn_frame.pack(fill="x", padx=50, pady=50)

        btn_frame.columnconfigure(0, weight=1)
        btn_frame.columnconfigure(1, weight=1)

        self.buttons = []
        for i in range(4):
            btn = tk.Button(
                btn_frame, 
                text="", 
                font=FONT_BTN, 
                bg=BTN_COLOR, 
                fg=TEXT_COLOR,
                activebackground=BTN_HOVER,
                activeforeground=TEXT_COLOR,
                relief="flat",
                height=2,
                command=lambda idx=i: self._on_click(idx)
            )
            btn.grid(row=i//2, column=i%2, sticky="ew", padx=10, pady=10)
            self.buttons.append(btn)

    def _refresh_question(self):
        q = self.game.current_question
        choices = self.game.current_choices

        self.lbl_question.config(text=q.text)
        
        for i, btn in enumerate(self.buttons):
            btn.config(text=choices[i], bg=BTN_COLOR, state="normal")

        self.lbl_score.config(text=f"Score: {self.game.score}, Question number: ({self.game.questions_asked})")

    def _on_click(self, idx):
        if self.input_locked or not self.game.is_running:
            return

        self.input_locked = True 
        
        is_correct = self.game.check_answer(idx)
        
        target_btn = self.buttons[idx]
        if is_correct:
            target_btn.config(bg=CORRECT_COLOR)
            delay = 100 
        else:
            target_btn.config(bg=WRONG_COLOR)
            delay = 300 

        self.root.after(delay, self._next_turn)

    def _next_turn(self):
        self.input_locked = False
        self.game.next_turn()
        self._refresh_question()

    def _handle_keypress(self, event):
        if self.input_locked: return
        
        key_map = {
            '1': 0, 'kp_1': 0,
            '2': 1, 'kp_2': 1,
            '3': 2, 'kp_3': 2,
            '4': 3, 'kp_4': 3
        }
        
        if event.keysym.lower() in key_map:
            idx = key_map[event.keysym.lower()]
            self._on_click(idx)

        if event.keysym.lower() in ['q', 'escape']:
            self.root.destroy()

    def _update_timer(self):
        if not self.game.is_running:
            self.end_game()
            return

        time_left = self.game.get_formatted_time()
        self.lbl_timer.config(text=time_left)
        
        if self.game.get_time_left() < 60:
            self.lbl_timer.config(fg=WRONG_COLOR)

        self.root.after(100, self._update_timer)

    def end_game(self):
        messagebox.showinfo("The End!", f"Your Result: {self.game.score} in 8 minutes.")
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = OptiverGUI(root)
    root.mainloop()