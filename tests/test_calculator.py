import math
import pytest
from core.calculator import Calculator
from core.evaluator import SafeEvaluator, EvaluationError

@pytest.mark.parametrize("expr,want",[("2+2",4),("20-5",15),("5*8",40),("100/4",25),
 ("(5+3)*2",16),("2**3",8),("0.5+1.25",1.75),("sqrt(81)",9),
 ("log(100)",2),("ln(e)",1),("factorial(5)",120),("5!",120),
 ("(2+3)!",120),("50%",.5),("2^3!",64)] )
def test_calculate(expr,want): assert math.isclose(SafeEvaluator().evaluate(expr),want,rel_tol=1e-9)

def test_trig_degrees(): assert math.isclose(SafeEvaluator("DEG").evaluate("sin(30)"),.5)
def test_trig_radians(): assert math.isclose(SafeEvaluator("RAD").evaluate("cos(0)"),1)
@pytest.mark.parametrize("expr",["1/0","sqrt(-1)","5.5!","(-1)!","171!","!5"])
def test_invalid_math(expr):
 with pytest.raises(EvaluationError): SafeEvaluator().evaluate(expr)
@pytest.mark.parametrize("expr",["__import__('os')","open('x')","x+1","[1,2]","2**101","1e100*1e100","9"*501,"2+"*80+"1"])
def test_rejects_unsafe_or_unbounded(expr):
 with pytest.raises(EvaluationError): SafeEvaluator().evaluate(expr)
def test_calculator_history(tmp_path):
 from core.history import History
 c=Calculator(History(tmp_path/"h.json")); assert c.calculate("5!")==120; assert len(c.history.items)==1
