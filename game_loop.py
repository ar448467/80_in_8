import time
from dataclasses import dataclass, field
from typing import List, Optional, Dict
from question_generator import DynamicGenerator, MathQuestion
from distractor_engine import DistractorEngine
from global_functions import clean_val

@dataclass
class QuestionResult:
    question_text: str
    user_answer: str
    correct_answer: str
    is_correct: bool
    time_taken: float  

class GameLoop:

    def __init__(self, duration_seconds: int = 480): 
        self.q_gen = DynamicGenerator()
        self.dist_engine = DistractorEngine()

        self.max_time = duration_seconds

        self.score = 0
        self.questions_asked = 0
        self.start_time = 0.0
        self.is_running = False

        self.current_question: Optional[MathQuestion] = None
        self.current_choices: List[str] = []
        self.question_start_time = 0.0

        self.history: List[QuestionResult] = []

    def start_game(self):
        self.score = 0
        self.questions_asked = 0
        self.history = []
        self.is_running = True
        self.start_time = time.time()
        self.next_turn()

    def next_turn(self):
        self.current_question = self.q_gen.generate()
        self.current_choices = self.dist_engine.get_choices(
            self.current_question.correct_value, 
            self.current_question.answer_type
        )
        self.question_start_time = time.time()
        self.questions_asked += 1

    def check_answer(self, user_choice_idx: int) -> bool:
        if not self.current_question:
            return False

        time_taken = time.time() - self.question_start_time
        
        try:
            user_ans_str = self.current_choices[user_choice_idx]
        except IndexError:
            user_ans_str = "INVALID"

        correct_ans_str = clean_val(self.current_question.correct_value)
        is_correct = (user_ans_str == correct_ans_str)

        if is_correct:
            self.score += 1
        else:
            self.score -= 1

        self.history.append(QuestionResult(
            question_text=self.current_question.text,
            user_answer=user_ans_str,
            correct_answer=correct_ans_str,
            is_correct=is_correct,
            time_taken=time_taken
        ))

        return is_correct

    def get_time_left(self) -> float:
        if self.questions_asked > 80:
            self.is_running = False

        if not self.is_running:
            return 0.0
        elapsed = time.time() - self.start_time
        remaining = self.max_time - elapsed
        
        if remaining <= 0:
            self.is_running = False
            return 0.0
        return remaining

    def get_formatted_time(self) -> str:
        seconds = int(self.get_time_left())
        m, s = divmod(seconds, 60)
        return f"{m:02d}:{s:02d}"

    def is_game_over(self) -> bool:
        return (self.get_time_left() <= 0 or self.questions_asked >= 80)