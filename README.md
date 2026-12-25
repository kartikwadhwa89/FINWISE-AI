# FinWise – Mutual Fund & SIP Planning Demo

FinWise is a beginner-friendly Flask web application that demonstrates a simple, rule-based mutual-fund category suggestion and an SIP future-value calculator.

> **Educational project only:** FinWise is not an AI/ML model, registered investment adviser, or source of personalized financial advice. The category suggestion is a small set of transparent rules. Return assumptions are hypothetical and are not guaranteed.

## Features

- Collects age, monthly income, monthly SIP amount, risk profile, investment goal, investment horizon, and an assumed annual return.
- Estimates the future value of end-of-month SIP contributions using the standard annuity formula.
- Shows a rule-based mutual-fund category suggestion.
- Validates form input on the server.
- Responsive HTML/CSS interface built with Flask templates.

## Project structure

```text
FINWISE-AI/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   ├── index.html
│   ├── planner.html
│   ├── result.html
│   └── error.html
└── static/
    └── css/
        └── style.css
```

## Run locally

Requires Python 3.10 or newer.

1. Clone the repository:
   ```bash
   git clone https://github.com/kartikwadhwa89/FINWISE-AI.git
   cd FINWISE-AI
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the app:
   ```bash
   python app.py
   ```
5. Open http://127.0.0.1:5000 in your browser.

## SIP calculation

For a monthly contribution (P), monthly rate (r), and total number of contributions (n), the estimated future value for end-of-month contributions is:

```text
FV = P × (((1 + r)^n - 1) / r)
```

where `r = annual_return / 12` and `n = years × 12`. If the assumed return is zero, the calculator returns `P × n`.

The result is an illustration based on a constant assumed rate. Actual mutual-fund returns vary and can be negative.

## Recommendation logic

The category suggestion is rule-based:
- Emergency-fund goal or low risk profile → Debt category.
- Moderate risk profile → Hybrid category.
- High risk with a long horizon and wealth-creation goal → Equity category.
- Other high-risk selections → Diversified equity category.

This is not an assessment of suitability and does not identify or recommend specific schemes.

## Testing

Run the test suite with:

```bash
pip install -r requirements.txt
pip install pytest
pytest
```

## Tech stack

- Python
- Flask
- HTML5
- CSS3
- Jinja templates
- Pytest (tests)

## Author

Kartik Wadhwa

