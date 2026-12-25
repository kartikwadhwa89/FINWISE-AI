from flask import Flask, render_template, request

app = Flask(__name__)

RISK_PROFILES = {"Low", "Moderate", "High"}
GOALS = {
    "Wealth Creation",
    "Retirement",
    "Buying a House",
    "Emergency Fund",
    "Child Education",
}
ALLOWED_YEARS = {5, 10, 15, 20, 30}
ALLOWED_RETURNS = {8.0, 10.0, 12.0, 15.0}


def calculate_sip_future_value(monthly_investment, annual_return_percent, years):
    """Estimate SIP future value for end-of-month contributions."""
    months = years * 12
    monthly_rate = annual_return_percent / 100 / 12
    if monthly_rate == 0:
        return round(monthly_investment * months)
    value = monthly_investment * (((1 + monthly_rate) ** months - 1) / monthly_rate)
    return round(value)


def get_fund_category(risk, goal, years):
    """Return an educational category suggestion using transparent rules."""
    if goal == "Emergency Fund" or risk == "Low":
        return "Debt Mutual Fund"
    if risk == "Moderate":
        return "Hybrid Mutual Fund"
    if risk == "High" and years >= 10 and goal == "Wealth Creation":
        return "Equity Mutual Fund"
    if risk == "High":
        return "Diversified Equity Mutual Fund"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/planner")
def planner():
    return render_template("planner.html")


@app.route("/recommend", methods=["POST"])
def recommend():
    try:
        age = int(request.form["age"])
        income = float(request.form["income"])
        investment = float(request.form["investment"])
        risk = request.form["risk"]
        goal = request.form["goal"]
        years = int(request.form["years"])
        return_rate = float(request.form["return_rate"])
    except (KeyError, TypeError, ValueError):
        return render_template("error.html", message="Please enter valid values in every field."), 400

    if not 18 <= age <= 100:
        message = "Age must be between 18 and 100."
    elif income <= 0 or investment <= 0:
        message = "Monthly income and investment must be greater than zero."
    elif investment > income:
        message = "Monthly investment cannot exceed monthly income."
    elif risk not in RISK_PROFILES or goal not in GOALS:
        message = "Please select a valid risk profile and investment goal."
    elif years not in ALLOWED_YEARS or return_rate not in ALLOWED_RETURNS:
        message = "Please select a valid investment duration and expected return."
    else:
        message = None

    if message:
        return render_template("error.html", message=message), 400

    future_value = calculate_sip_future_value(investment, return_rate, years)
    recommendation = get_fund_category(risk, goal, years)

    return render_template(
        "result.html",
        recommendation=recommendation,
        age=age,
        income=income,
        investment=investment,
        risk=risk,
        goal=goal,
        years=years,
        return_rate=return_rate,
        future_value=future_value,
    )


@app.errorhandler(404)
def not_found(_error):
    return render_template("error.html", message="The page you requested could not be found."), 404


if __name__ == "__main__":
    app.run(debug=True)
