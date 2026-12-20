"""Restricted AST arithmetic evaluator; user text is never executed as Python."""
import ast
import math
import operator
import re

class EvaluationError(ValueError):
    """An invalid, unsafe, or unsupported calculator expression."""

class SafeEvaluator:
    MAX_EXPRESSION_LENGTH = 500
    MAX_AST_NODES = 100
    MAX_DEPTH = 30
    MAX_MAGNITUDE = 1e100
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
        if type(x) is not int or x < 0 or x > 170:
            raise EvaluationError("factorial requires an integer from 0 to 170")
        return math.factorial(x)

    @staticmethod
    def _factorial_syntax(expression):
        """Rewrite postfix factorials to allowlisted calls, e.g. (2+3)! -> factorial((2+3))."""
        while "!" in expression:
            end = expression.index("!")
            j = end - 1
            while j >= 0 and expression[j].isspace(): j -= 1
            if j < 0: raise EvaluationError("Factorial needs a preceding value")
            if expression[j] == ')':
                depth, start = 1, j - 1
                while start >= 0 and depth:
                    if expression[start] == ')': depth += 1
                    elif expression[start] == '(': depth -= 1
                    start -= 1
                if depth: raise EvaluationError("Invalid factorial expression")
                start += 1
                # Include a function name immediately before the opening parenthesis.
                name_end = start - 1
                name_start = name_end
                while name_start >= 0 and (expression[name_start].isalnum() or expression[name_start] == '_'): name_start -= 1
                if name_start + 1 < start and (name_start < 0 or not (expression[name_start].isalnum() or expression[name_start] == '_')):
                    start = name_start + 1
            elif expression[j].isalnum() or expression[j] == '.':
                start = j
                while start > 0 and (expression[start-1].isalnum() or expression[start-1] in '._'): start -= 1
            else: raise EvaluationError("Factorial needs a number or parenthesized expression")
            operand = expression[start:end].strip()
            expression = expression[:start] + "factorial(" + operand + ")" + expression[end+1:]
        return expression

    def evaluate(self, expression):
        if not isinstance(expression, str) or len(expression) > self.MAX_EXPRESSION_LENGTH:
            raise EvaluationError("Invalid or overly long expression")
        expression = self._factorial_syntax(expression.replace("^", "**").replace("π", "pi"))
        expression = re.sub(r"(?<=\d)%", "/100", expression)
        try:
            tree = ast.parse(expression, mode="eval")
        except (SyntaxError, ValueError, MemoryError, RecursionError):
            raise EvaluationError("Invalid expression") from None
        if sum(1 for _ in ast.walk(tree)) > self.MAX_AST_NODES:
            raise EvaluationError("Expression is too complex")
        result = self._visit(tree.body, 0)
        return self._bounded(result)

    def _bounded(self, value):
        if isinstance(value, complex) or type(value) not in (int, float):
            raise EvaluationError("Unsupported numeric result")
        if abs(value) > self.MAX_MAGNITUDE:
            raise EvaluationError("Result is outside the supported range")
        if isinstance(value, float) and not math.isfinite(value):
            raise EvaluationError("Result is outside the supported range")
        return value

    def _visit(self, node, depth):
        if depth > self.MAX_DEPTH: raise EvaluationError("Expression is too deeply nested")
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return self._bounded(node.value)
        if isinstance(node, ast.Name) and node.id in ("pi", "e"):
            return math.pi if node.id == "pi" else math.e
        if isinstance(node, ast.BinOp) and type(node.op) in self._binary:
            a, b = self._visit(node.left, depth+1), self._visit(node.right, depth+1)
            if isinstance(node.op, ast.Pow) and abs(b) > 100: raise EvaluationError("Exponent is too large")
            try: return self._bounded(self._binary[type(node.op)](a, b))
            except EvaluationError: raise
            except (ArithmeticError, OverflowError, ValueError) as exc: raise EvaluationError(str(exc) or "Math domain error") from None
        if isinstance(node, ast.UnaryOp) and type(node.op) in self._unary:
            return self._bounded(self._unary[type(node.op)](self._visit(node.operand, depth+1)))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in self.functions and len(node.args) == 1 and not node.keywords:
            try: return self._bounded(self.functions[node.func.id](self._visit(node.args[0], depth+1)))
            except EvaluationError: raise
            except (ArithmeticError, OverflowError, ValueError) as exc: raise EvaluationError(str(exc) or "Math domain error") from None
        raise EvaluationError("Unsupported expression")
