from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/planner")
def planner():
    return render_template("planner.html")


@app.route("/recommend", methods=["POST"])
def recommend():

    age = request.form["age"]
    income = request.form["income"]
    investment = float(request.form["investment"])
    risk = request.form["risk"]
    goal = request.form["goal"]

    # SIP Calculation
    annual_return = 0.12
    monthly_return = annual_return / 12
    months = 20 * 12

    future_value = investment * (((1 + monthly_return) ** months - 1) / monthly_return) * (1 + monthly_return)
    future_value = round(future_value)

    # Recommendation Logic
    if risk == "High" and goal == "Wealth Creation":
        recommendation = "Equity Mutual Fund"

    elif risk == "High":
        recommendation = "Flexi Cap Mutual Fund"

    elif risk == "Moderate":
        recommendation = "Hybrid Mutual Fund"

    else:
        recommendation = "Debt Mutual Fund"

    return render_template(
        "result.html",
        recommendation=recommendation,
        age=age,
        income=income,
        investment=investment,
        risk=risk,
        goal=goal,
        future_value=future_value
    )


if __name__ == "__main__":
    app.run(debug=True)