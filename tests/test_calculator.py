import math
import pytest
from core.calculator import Calculator
from core.evaluator import SafeEvaluator, EvaluationError
@pytest.mark.parametrize("expr,want",[("2+2",4),("20-5",15),("5*8",40),("100/4",25),("(5+3)*2",16),("2**3",8),("0.5+1.25",1.75),("sqrt(81)",9),("log(100)",2),("ln(e)",1),("factorial(5)",120),("50%",.5)])
def test_calculate(expr,want): assert math.isclose(SafeEvaluator().evaluate(expr),want,rel_tol=1e-9)
def test_trig_degrees(): assert math.isclose(SafeEvaluator("DEG").evaluate("sin(30)"),.5)
def test_divide_zero():
 with pytest.raises(EvaluationError): SafeEvaluator().evaluate("1/0")
@pytest.mark.parametrize("expr",["__import__('os')","open('x')","x+1","[1,2]","2**1001"])
def test_rejects_unsafe(expr):
 with pytest.raises(EvaluationError): SafeEvaluator().evaluate(expr)
def test_calculator_history(tmp_path):
 from core.history import History
 c=Calculator(History(tmp_path/"h.json")); assert c.calculate("2+2")==4; assert len(c.history.items)==1
