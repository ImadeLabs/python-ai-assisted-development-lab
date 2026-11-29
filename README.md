# Python AI-Assisted Development Lab

A small portfolio repository demonstrating a practical AI-assisted Python workflow: generating and improving reusable functions, reviewing code, writing tests, diagnosing errors, and refactoring notebook code into a reusable module.

## Project contents

- `functions.py` — reusable functions for name normalization, discounts, sales summaries, and word counts.
- `test_functions.py` — pytest unit tests, including parameterized validation tests.
- `debugging_examples.py` — safe debugging examples and deliberate error handling.
- `notebook_refactoring.ipynb` — notebook walkthrough from exploratory code to reusable functions.
- `requirements.txt` — project dependency.

## Setup

Requires Python 3.10 or newer.

```bash
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS/Linux**
```bash
source source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run tests

```bash
pytest -v
```

## Run debugging examples

```bash
python debugging_examples.py
```

To demonstrate a traceback and practice debugging, open the file and try calling `safe_average([])`. Read the exception message, identify the cause, and verify that the function handles invalid input intentionally.

## Notebook

Open `notebook_refactoring.ipynb` in Jupyter Notebook, VS Code, or Google Colab. The notebook demonstrates exploratory calculations, an initially inline implementation, a refactored reusable function, and a validation step.

## How AI assisted development was used

AI assistance was used as a development partner to:

1. Propose function structure and docstrings.
2. Suggest edge cases and input validation.
3. Draft pytest test cases.
4. Explain error messages and possible debugging strategies.
5. Suggest refactoring notebook code into a reusable module.

The developer reviewed the code, ran tests, and validated the expected results. AI-generated code is not accepted without review and testing.

## Evidence / validation

- Unit tests are written with `pytest`.
- Tests cover normal inputs, empty inputs, and invalid values.
- Functions include type hints and docstrings.
- The notebook shows a practical refactoring workflow.

## License

MIT — use, modify, and share this demonstration repository.
