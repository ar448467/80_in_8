import random
from typing import List
from global_functions import AnswerType, clean_val

class DistractorEngine:

    def get_choices(self, correct_val: float, type_hint: AnswerType) -> List[str]:
        distractors = set()
        
        safety_counter = 0
        while len(distractors) < 3 and safety_counter < 20:
            safety_counter += 1
            
            val = 0.0
            if type_hint == AnswerType.INTEGER:
                val = self._generate_int_distractor(correct_val)
            else:
                val = self._generate_float_distractor(correct_val)

            formatted_dist = clean_val(val)
            
            if formatted_dist != clean_val(correct_val):
                distractors.add(formatted_dist)

        while len(distractors) < 3:
            distractors.add(clean_val(correct_val + random.randint(1, 10)))

        choices = list(distractors)
        choices.append(clean_val(correct_val))
        random.shuffle(choices)
        
        return choices

    def _generate_int_distractor(self, val: float) -> float:
        strategy = random.random()
        
        if strategy < 0.3:
            return val + random.choice([-1, 1])
        
        elif strategy < 0.6:
            return random.choice([
                val * 10,
                val + 10,
                val - 10
            ])
            
        else:
            offset = random.randint(2, 8)
            return val + random.choice([-offset, offset])

    def _generate_float_distractor(self, val: float) -> float:
        strategy = random.random()
        
        if strategy < 0.4:
            if val == 0: return 0.1 
            return random.choice([val * 10, val / 10])

        elif strategy < 0.7:
            return val + random.choice([0.1, -0.1, 0.5, -0.5, 0.01])

        else:
            return val + random.uniform(-0.5, 0.5)

if __name__ == "__main__":
    engine = DistractorEngine()
    print("--- Testowanie Zmyłek ---")
    
    test_cases = [
        (15.0, AnswerType.INTEGER),     
        (0.0, AnswerType.INTEGER),       
        (1.0, AnswerType.INTEGER),       
        (100.0, AnswerType.INTEGER),     
        (2500.0, AnswerType.INTEGER),    
        (-5.0, AnswerType.INTEGER),      

        (0.25, AnswerType.DECIMAL),      
        (0.1, AnswerType.DECIMAL),       
        (0.125, AnswerType.DECIMAL),     
        (0.01, AnswerType.DECIMAL),   
        (4.5, AnswerType.DECIMAL),       
        (99.9, AnswerType.DECIMAL),      

        (0.5, AnswerType.FRACTION),            
        (0.75, AnswerType.FRACTION),           
        (0.33333333, AnswerType.FRACTION),    
        (1.5, AnswerType.FRACTION),            
        (0.14285714, AnswerType.FRACTION),     
    ]
    
    for val, type_hint in test_cases:
        choices = engine.get_choices(val, type_hint)
        print(f"Pytanie: {clean_val(val)} [{type_hint.name}] -> Opcje: {choices}")