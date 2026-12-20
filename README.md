# Advanced Smart Calculator

**Developer / Creator: `legend.coder`**

A desktop calculator evolved from this repository's existing Python calculator. It keeps the legacy command-line modules and adds a modular scientific engine, a CustomTkinter interface, safe local history, and Persian phrase parsing.

## Implemented

- Desktop calculator in CustomTkinter with dark appearance, resize-aware layout, calculation history, DEG/RAD selector, and About dialog.
- Addition, subtraction, multiplication, division, modulo, percent (`50%` means `0.5`), powers (`^` or `**`), parentheses and decimal values.
- `sqrt`, `sin`, `cos`, `tan`, `log` (base 10), `ln`, `abs`, `factorial` (postfix `!` and `factorial(x)`), plus `pi` and `e`.
- Keyboard actions and GUI buttons share the same dispatch function. Enter evaluates, Backspace deletes, Escape clears.
- Restricted AST evaluation; no Python `eval`. Expression length, AST node/depth and numeric magnitudes are bounded.
- Local calculation history is stored outside the repository at `~/.advanced_smart_calculator/history.json`.
- Persian number and math phrase conversion is implemented as a parser module, not a speech recognizer.
- The previous CLI calculator and export helper remain available in `calculator.py` and `file_manager.py`.

## Not implemented / limitations

- **No live voice recognition or audio capture.** Microphone control is disabled. The phrase parser only transforms supplied text; no Persian ASR engine, microphone device handling, thread/queue, or live ON/OFF lifecycle exists. No audio is recorded or sent to a service.
- Windows EXE packaging has not been built or tested.
- The GUI requires Tk support in the local Python installation; no Windows 10/11 runtime test was available in the development environment.

## Requirements

Python 3.10 or newer and a Python installation that includes Tk/Tcl desktop support. Windows 10/11 64-bit is the intended desktop target. Standard calculator engine tests run without a graphical display. Normal use requires no administrator rights, credentials, microphone, or internet service.

## Install and run

```bash
python -m venv .venv
```

Windows Command Prompt:

```bat
.venv\Scripts\activate
python -m pip install -r requirements.txt
python main.py
```

On Linux/macOS, activate with `source .venv/bin/activate`, then run the same pip and Python commands. To run tests, install pytest in the environment (`python -m pip install pytest`) and run `python -m pytest -q`.

## Project structure

```text
main.py                    CustomTkinter desktop launcher
calculator.py              Original interactive calculator (retained)
file_manager.py             Original history/export helper (retained)
core/calculator.py          Calculator facade
core/evaluator.py           Restricted AST evaluator
core/history.py             Private local history
gui/                        CustomTkinter desktop window
voice/                       Persian phrase/number parser only
input_handlers/              Shared keyboard event mapping
config/                      Application metadata
assets/                      Reserved for application assets
tests/                       Evaluator, parser, keyboard and security tests
```

The desktop app writes JSON history under the user's home directory. The original CLI's `file_manager.py` retains its export/history behavior separately.

## Build a Windows executable (untested)

PyInstaller is not currently a project dependency and packaging has not been validated. As an experiment on Windows, install it in the virtual environment and test the output on a clean desktop system:

```bat
python -m pip install pyinstaller
pyinstaller --onefile --windowed --name AdvancedSmartCalculator main.py
```

No speech model is bundled.

## Security and privacy

The desktop app has no configured API key or online service. `.env` files, virtual environments, cache/log files, audio recordings, local history, database files, exports and build outputs are ignored by Git. Local history is user data and is not tracked. The retained CLI export helper accepts a user-provided export path; export only to trusted locations. No license is stated because the repository does not specify one.
