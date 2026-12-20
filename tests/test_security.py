import ast
from pathlib import Path
def test_no_eval_calls():
 for path in Path(".").rglob("*.py"):
  if any(part in {".git",".venv","__pycache__"} for part in path.parts): continue
  tree=ast.parse(path.read_text(encoding="utf8"))
  assert not any(isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=="eval" for n in ast.walk(tree)),path
