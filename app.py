from flask import Flask, render_template, request
import tax_engine
import investment_engine
import health_engine

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    results = None
    if request.method == 'POST':
        # Get data from the web form 
        income = float(request.form['income'])
        age = int(request.form['age'])
        expenses = float(request.form['expenses'])
        risk = request.form['risk']

        # Use your existing modular engines 
        tax = tax_engine.calculate_total_tax(income)
        equity, debt = investment_engine.get_allocation(age, risk)
        efund, savings = health_engine.get_financial_health(expenses, income)

        results = {
            "tax": f"{tax:,.2f}",
            "allocation": f"{equity}% Equity / {debt}% Debt",
            "efund": f"{efund:,.2f}",
            "savings": f"{savings:,.2f}"
        }

    return render_template('index.html', results=results)

if __name__ == '__main__':
    app.run(debug=True)