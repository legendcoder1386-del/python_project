from .evaluator import SafeEvaluator
from .history import History

class Calculator:
    def __init__(self, history=None):
        self.evaluator = SafeEvaluator()
        self.history = history or History()
    def calculate(self, expression):
        result = self.evaluator.evaluate(expression)
        self.history.add(expression, result)
        return result
