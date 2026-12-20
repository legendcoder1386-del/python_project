# Advanced Smart Calculator

**Developer / Creator: `legend.coder`**

A modular Python desktop calculator built on the repository's existing calculator. It includes a resizable dark desktop interface, a restricted AST-based scientific expression evaluator, keyboard input, angle selection, and private local calculation history. The original command-line calculator modules remain in the repository for compatibility.

## Features

- Addition, subtraction, multiplication, division, modulo, percentage, powers, parentheses and decimals.
- `sqrt`, `sin`, `cos`, `tan`, `log` (base 10), `ln`, `abs`, `factorial`, constants `pi` and `e`; DEG/RAD selection.
- Safe evaluation through a strict AST allowlist (never Python `eval`). Input length, AST depth and exponent bounds are limited.
- Keyboard digits/operators, Enter, Backspace and Escape; click buttons use the same action path.
- History stored locally at `~/.advanced_smart_calculator/history.json`; it is not part of the repository. Clear it from the application.
- Responsive Tk desktop UI. CustomTkinter is included as a dependency, but the application currently uses the standard Tk widgets for dependable fallback and does not yet provide a CustomTkinter-rendered interface.

## Voice input status

Persian number/phrase conversion is provided as a parser module and covered for the requested example phrases. **Live microphone capture and speech recognition are not implemented or enabled in this build.** The GUI deliberately shows a disabled microphone indicator rather than implying that voice works. There is no selected speech engine/model, audio thread, microphone permission flow, or live transcription. Therefore no audio is recorded or sent online. A future recognizer would need a Persian-capable model (for example a user-installed multilingual Whisper model), explicit consent, optional audio dependencies, and a cancellable worker/GUI queue. Whisper-style segment transcription is not true word-by-word streaming; partial text must not be fabricated.

## Requirements

Python 3.10+ (tested here with Python 3.11). Tkinter must be available in the Python installation. Windows 10/11 64-bit is the primary target; the UI also uses Tk on other supported desktop systems. Ordinary use does not need administrator privileges, internet access, a microphone, or credentials.

## Install and run

```bash
python -m venv .venv
```

Windows PowerShell / Command Prompt:

```bat
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Linux/macOS activation: `source .venv/bin/activate`. If you only want the calculation engine, it uses the Python standard library and can be imported without GUI or optional packages.

## Project structure

```text
main.py                 Desktop launcher
calculator.py           Original interactive calculator (retained)
file_manager.py          Original history/export helper (retained)
core/                   Calculator, safe evaluator, private history
 gui/                    Desktop window
voice/                  Persian number/command parser (not live ASR)
input_handlers/          Keyboard and parser adapter
config/                 Application metadata/settings
assets/                 Reserved for application assets
tests/                  Evaluator, parser and security tests
```

The original `file_manager.py` supports the legacy CLI and Excel/JSON/TXT export. The new desktop app uses private JSON history and does not call that legacy export interface.

## Build a Windows executable

PyInstaller is not currently pinned or tested. To experiment in a Windows virtual environment:

```bat
pip install pyinstaller
pyinstaller --onefile --windowed --name AdvancedSmartCalculator main.py
```

Validate the resulting `dist` build on a clean Windows machine with Tk installed. Build outputs and `.spec` files are ignored by Git. No speech model is bundled.

## Tests

```bash
python -m pip install pytest
python -m pytest -q
```

Tests cover arithmetic precedence, parentheses, scientific operations, errors, parser examples, history and rejection of arbitrary code. GUI interaction and microphone/thread lifecycle tests are not applicable until live microphone support exists.

## Security and privacy

No API key or network service is configured. `.env` files, virtual environments, caches, logs, audio, databases, exports, and the legacy `history.xlsx` are ignored. Local history is user data and stays outside this repository. Do not put credentials or personal data in source control. The legacy `file_manager.py` accepts user-selected export paths for its CLI; use only trusted paths. No license is declared because the repository does not specify one.
