import json
from pathlib import Path

class History:
    """Private local history, stored in the user's application-data directory."""
    def __init__(self, path=None):
        self.path = Path(path) if path else Path.home() / ".advanced_smart_calculator" / "history.json"
        self.items = []
        try:
            raw = json.loads(self.path.read_text(encoding="utf-8"))
            if isinstance(raw, list): self.items = [x for x in raw[-500:] if isinstance(x, dict) and set(x) >= {"expression", "result"}]
        except (OSError, ValueError): pass
    def add(self, expression, result):
        self.items.append({"expression": expression, "result": str(result)})
        self.items = self.items[-500:]
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            self.path.write_text(json.dumps(self.items, ensure_ascii=False, indent=2), encoding="utf-8")
        except OSError: pass
    def clear(self):
        self.items.clear()
        try: self.path.unlink(missing_ok=True)
        except OSError: pass
