
from flask import Flask, render_template_string, request, redirect
from database import get_connection

app = Flask(__name__)

@app.route("/edit/<int:expense_id>", methods=["GET", "POST"])
def edit_expense(expense_id):
    conn = get_connection()

    if request.method == "POST":
        conn.execute("""
            UPDATE expenses
            SET date = ?, category = ?, amount = ?,
                payment = ?, description = ?
            WHERE id = ?
        """, (
            request.form["date"],
            request.form["category"],
            float(request.form["amount"]),
            request.form["payment"],
            request.form["description"],
            expense_id
        ))

        conn.commit()
        conn.close()
        return redirect("/")

    expense = conn.execute(
        "SELECT * FROM expenses WHERE id = ?",
        (expense_id,)
    ).fetchone()

    conn.close()

    if expense is None:
        return "Expense not found", 404

    return render_template_string("""
        <h1>Edit Expense</h1>

        <form method="POST">
            <input type="date" name="date"
                   value="{{ expense.date }}" required>

            <select name="category">
                {% for cat in categories %}
                <option value="{{ cat }}"
                {% if expense.category == cat %}selected{% endif %}>
                    {{ cat }}
                </option>
                {% endfor %}
            </select>

            <input type="number" name="amount" step="0.01"
                   value="{{ expense.amount }}" required>

            <select name="payment">
                {% for pay in payments %}
                <option value="{{ pay }}"
                {% if expense.payment == pay %}selected{% endif %}>
                    {{ pay }}
                </option>
                {% endfor %}
            </select>

            <input type="text" name="description"
                   value="{{ expense.description or '' }}">

            <button type="submit">Update Expense</button>
        </form>
    """, expense=expense,
         categories=["Food", "Travel", "Shopping", "Education", "Utilities", "Other"],
         payments=["Cash", "UPI", "Card", "Bank Transfer"])


@app.route("/delete/<int:expense_id>")
def delete_expense(expense_id):
    conn = get_connection()

    conn.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        conn = get_connection()

        conn.execute("""
            INSERT INTO expenses
            (date, category, amount, payment, description)
            VALUES (?, ?, ?, ?, ?)
        """, (
            request.form["date"],
            request.form["category"],
            float(request.form["amount"]),
            request.form["payment"],
            request.form["description"]
        ))

        conn.commit()
        conn.close()

        return redirect("/")

    conn = get_connection()
    expenses = conn.execute(
        "SELECT * FROM expenses ORDER BY id DESC"
    ).fetchall()

    total = conn.execute(
        "SELECT SUM(amount) FROM expenses"
    ).fetchone()[0] or 0

    conn.close()

    return render_template_string("""
    <h1>Personal Expense Tracker</h1>
    <h2>Total Expenses: ₹{{ total }}</h2>

    <h3>Add Expense</h3>

    <form method="POST">
        <input type="date" name="date" required>

        <select name="category">
            <option>Food</option>
            <option>Travel</option>
            <option>Shopping</option>
            <option>Education</option>
            <option>Utilities</option>
            <option>Other</option>
        </select>

        <input type="number" name="amount"
               step="0.01" placeholder="Amount" required>

        <select name="payment">
            <option>Cash</option>
            <option>UPI</option>
            <option>Card</option>
            <option>Bank Transfer</option>
        </select>

        <input type="text" name="description"
               placeholder="Description">

        <button type="submit">Add Expense</button>
    </form>

    <h3>All Expenses</h3>

    
<table border="1" cellpadding="8">
    <tr>
        <th>Date</th>
        <th>Category</th>
        <th>Amount</th>
        <th>Payment</th>
        <th>Description</th>
        <th>Edit</th>
        <th>Action</th>
    </tr>

    {% for expense in expenses %}
    <tr>
        <td>{{ expense.date }}</td>
        <td>{{ expense.category }}</td>
        <td>₹{{ expense.amount }}</td>
        <td>{{ expense.payment }}</td>
        <td>{{ expense.description }}</td>
        <td>
    <a href="/edit/{{ expense.id }}">Edit</a>
</td>
        <td>
            <a href="/delete/{{ expense.id }}"
               onclick="return confirm('Delete this expense?')">
               Delete
            </a>
        </td>
    </tr>
    {% endfor %}
</table>

    """, expenses=expenses, total=total)


if __name__ == "__main__":
    app.run(debug=True)
