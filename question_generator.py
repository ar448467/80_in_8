import random
from dataclasses import dataclass
from fractions import Fraction
from global_functions import AnswerType, clean_val

@dataclass
class Operand:
    value: float          
    label: str             
    type_hint: AnswerType  

class RawFraction:
    def __init__(self, n: int, d: int):
        self.n = n
        self.d = d
    
    @property
    def value(self) -> float:
        return self.n / self.d
    
    def __str__(self):
        f = Fraction(self.n, self.d)
        if f.denominator == 1:
            return str(f.numerator)
        return f"({f.numerator}/{f.denominator})"

@dataclass
class MathQuestion:
    text: str             
    correct_value: float   
    answer_type: AnswerType 

class DynamicGenerator:
    def __init__(self):
        self.denominators = [2, 3, 4, 5, 6, 8, 10, 20, 25]

    def _generate_fraction(self) -> Operand:
        d = random.choice(self.denominators)
        n = random.randint(d + 1, d * 2) if random.random() > 0.8 else random.randint(1, d - 1)
        raw = RawFraction(n, d)
        return Operand(raw.value, str(raw), AnswerType.FRACTION)

    def _generate_int(self, min_val=2, max_val=50) -> Operand:
        val = random.randint(min_val, max_val)
        return Operand(float(val), clean_val(val), AnswerType.INTEGER)

    def _generate_decimal(self) -> Operand:
        if random.random() > 0.5:
            val = random.choice([0.1, 0.2, 0.25, 0.5, 0.75, 1.5, 2.5, 0.125, 0.33]) 
        else:
            val = round(random.uniform(0.1, 9.9), 1)
        return Operand(val, clean_val(val), AnswerType.DECIMAL)

    def generate(self) -> MathQuestion:
        if random.random() < 0.5: return self._generate_mixed()
        else: return self._generate_pure()

    def _generate_mixed(self) -> MathQuestion:
        mode = random.choice(['div', 'mult', 'add_sub'])
        
        if mode == 'div':
            res = self._generate_int(2, 30)
            denom = random.choice([2, 4, 5, 8])
            num = random.choice([1, 3])
            b_val = num / denom
            b_lbl = f"({num}/{denom})"
            
            c_val = random.randint(1, 10) * denom
            a_val = c_val * b_val
            
            op_a = Operand(a_val, clean_val(a_val), AnswerType.INTEGER)
            op_b = Operand(b_val, b_lbl, AnswerType.FRACTION)
            op_c = Operand(float(c_val), clean_val(c_val), AnswerType.INTEGER)
            
            return self._format(op_a, '/', op_b, op_c)

        elif mode == 'mult':
            op1 = self._generate_fraction()
            op2 = self._generate_int(2, 20)
            res_val = op1.value * op2.value
            type_hint = AnswerType.INTEGER if float(clean_val(res_val)).is_integer() else AnswerType.DECIMAL
            res_op = Operand(res_val, clean_val(res_val), type_hint)
            return self._format(op1, '*', op2, res_op)

        else: 
            op1 = self._generate_decimal()
            op2 = self._generate_fraction()
            res_val = op1.value + op2.value
            res_op = Operand(res_val, clean_val(res_val), AnswerType.DECIMAL)
            return self._format(op1, '+', op2, res_op)

    def _generate_pure(self) -> MathQuestion:
        cat = random.choice(['int', 'dec', 'frac'])
        op = random.choice(['+', '-', '*', '/'])

        if cat == 'int': return self._pure_int(op)
        elif cat == 'dec': return self._pure_dec(op)
        else: return self._pure_frac(op)

    def _pure_int(self, op) -> MathQuestion:
        maximum_a = 50 if random.random() < 0.6 else 500
        maximum_b = 50 if random.random() < 0.6 else 500

        a = self._generate_int(5, maximum_a)
        b = self._generate_int(5, maximum_b)
        if op in ['*', '/']: a, b = self._generate_int(2, 22), self._generate_int(2, 22)
        
        if op == '/' or op == '-': 
             res_val = a.value * b.value if op == '/' else a.value + b.value
             res = Operand(res_val, clean_val(res_val), AnswerType.INTEGER)
             return self._format(res, op, a, b)
        
        res_val = a.value + b.value if op == '+' else a.value * b.value
        res = Operand(res_val, clean_val(res_val), AnswerType.INTEGER)
        return self._format(a, op, b, res)

    def _pure_dec(self, op) -> MathQuestion:
        a, b = self._generate_decimal(), self._generate_decimal()
        if op == '*': 
             a = Operand(round(random.randint(1,9)/10, 1), str(round(random.randint(1,9)/10, 1)), AnswerType.DECIMAL)
             b = Operand(round(random.randint(1,9)/10, 1), str(round(random.randint(1,9)/10, 1)), AnswerType.DECIMAL)

        val = 0
        if op == '+': val = a.value + b.value
        elif op == '-': val = abs(a.value - b.value)
        elif op == '*': val = a.value * b.value
        elif op == '/': 
            b = self._generate_int(2, 10)
            val = a.value * b.value
            res = Operand(val, clean_val(val), AnswerType.DECIMAL)
            return self._format(res, '/', b, a)

        res = Operand(val, clean_val(val), AnswerType.DECIMAL)
        if op == '-' and b.value > a.value: a, b = b, a
        return self._format(a, op, b, res)

    def _pure_frac(self, op) -> MathQuestion:
        return self._generate_mixed()

    def _format(self, op1, symbol, op2, res) -> MathQuestion:
        missing = random.choice([0, 1, 2])
        
        l1 = op1.label if '(' in op1.label else clean_val(op1.value)
        l2 = op2.label if '(' in op2.label else clean_val(op2.value)
        lr = res.label if '(' in res.label else clean_val(res.value)

        parts = [l1, symbol, l2, "=", lr]
        correct_val = 0.0
        ans_type = AnswerType.INTEGER
        
        if missing == 0:
            parts[0] = "?"
            correct_val = op1.value
            ans_type = op1.type_hint
        elif missing == 1:
            parts[2] = "?"
            correct_val = op2.value
            ans_type = op2.type_hint
        else:
            parts[4] = "?"
            correct_val = res.value
            ans_type = res.type_hint
            
        return MathQuestion(" ".join(parts), correct_val, ans_type)


if __name__ == "__main__":
    gen = DynamicGenerator()
    print("--- TEST FINALNY ---")
    for i in range(80):
        q = gen.generate()
        print(f"{i+1}. {q.text:30} | Odp: {clean_val(q.correct_value)}")
