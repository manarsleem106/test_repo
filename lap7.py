import itertools

class TACGenerator:
    def __init__(self):
        self.temp_counter = itertools.count(1)
        self.code = []

    def new_temp(self):
        return f"t{next(self.temp_counter)}"

    def generate(self, expr):
        # expr is either a tuple (op, left, right) or an operand
        if isinstance(expr, tuple):
            op, left, right = expr
            l = self.generate(left)
            r = self.generate(right) 
            temp = self.new_temp()
            self.code.append(f"{temp} = {l} {op} {r}")
            return temp
        else:
            return expr

    def print_code(self):
        for line in self.code:
            print(line)

# Example: a = b * 60 + c
expr = ('+', ('*', 'b', '60'), 'c')
tac = TACGenerator()
result = tac.generate(expr)
tac.code.append(f"a = {result}")
tac.print_code()