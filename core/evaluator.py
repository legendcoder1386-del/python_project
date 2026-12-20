"""Safe arithmetic expression evaluator; never executes user-supplied code."""
import ast
import math
import operator
import re

class EvaluationError(ValueError):
    pass

class SafeEvaluator:
    _binary = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
               ast.Div: operator.truediv, ast.Pow: operator.pow, ast.Mod: operator.mod}
    _unary = {ast.UAdd: operator.pos, ast.USub: operator.neg}

    def __init__(self, angle_mode="DEG"):
        self.angle_mode = angle_mode
        self.functions = {"sqrt": math.sqrt, "sin": self._sin, "cos": self._cos,
                          "tan": self._tan, "log": math.log10, "ln": math.log,
                          "abs": abs, "factorial": self._factorial}

    def _trig(self, fn, x): return fn(math.radians(x) if self.angle_mode == "DEG" else x)
    def _sin(self, x): return self._trig(math.sin, x)
    def _cos(self, x): return self._trig(math.cos, x)
    def _tan(self, x): return self._trig(math.tan, x)
    @staticmethod
    def _factorial(x):
        if not isinstance(x, int) or x < 0 or x > 1000: raise EvaluationError("factorial requires an integer from 0 to 1000")
        return math.factorial(x)

    def evaluate(self, expression):
        if not isinstance(expression, str) or len(expression) > 500: raise EvaluationError("Invalid or overly long expression")
        expression = expression.replace("^", "**").replace("π", "pi")
        expression = re.sub(r"(?<=\d)%", "/100", expression)
        try: tree = ast.parse(expression, mode="eval")
        except (SyntaxError, ValueError): raise EvaluationError("Invalid expression") from None
        result = self._visit(tree.body, 0)
        if isinstance(result, complex) or not math.isfinite(float(result)): raise EvaluationError("Result is outside the supported range")
        return result

    def _visit(self, node, depth):
        if depth > 30: raise EvaluationError("Expression is too deeply nested")
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            if abs(node.value) > 1e100: raise EvaluationError("Number is too large")
            return node.value
        if isinstance(node, ast.Name) and node.id in ("pi", "e"):
            return math.pi if node.id == "pi" else math.e
        if isinstance(node, ast.BinOp) and type(node.op) in self._binary:
            a, b = self._visit(node.left, depth+1), self._visit(node.right, depth+1)
            if isinstance(node.op, ast.Pow) and abs(b) > 1000: raise EvaluationError("Exponent is too large")
            try: return self._binary[type(node.op)](a, b)
            except (ArithmeticError, OverflowError, ValueError) as exc: raise EvaluationError(str(exc) or "Math domain error") from None
        if isinstance(node, ast.UnaryOp) and type(node.op) in self._unary: return self._unary[type(node.op)](self._visit(node.operand, depth+1))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in self.functions and len(node.args) == 1 and not node.keywords:
            try: return self.functions[node.func.id](self._visit(node.args[0], depth+1))
            except (ArithmeticError, OverflowError, ValueError) as exc: raise EvaluationError(str(exc) or "Math domain error") from None
        raise EvaluationError("Unsupported expression")
