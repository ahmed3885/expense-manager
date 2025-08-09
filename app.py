from flask import Flask, render_template, request, redirect, send_file
import csv
from datetime import datetime
from collections import defaultdict

app = Flask(__name__)

# صفحة الترحيب مع دعم اختيار اللغة
@app.route("/")
def welcome():
    lang = request.args.get("lang", "en")
    return render_template("welcome.html", lang=lang)

# صفحة إدخال المصروفات
@app.route("/entry")
def entry():
    expenses = []
    try:
        with open("expenses.csv", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file, fieldnames=["item", "amount", "category", "date"])
            expenses = list(reader)
    except FileNotFoundError:
        pass
    return render_template("entry.html", expenses=expenses)

# حفظ مصروف جديد
@app.route("/save", methods=["POST"])
def save():
    item = request.form["item"]
    amount = request.form["amount"]
    category = request.form["category"]
    date = datetime.now().strftime("%Y-%m-%d")
    with open("expenses.csv", mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([item, amount, category, date])
    return redirect("/entry")

# مسح جميع المصروفات
@app.route("/clear", methods=["POST"])
def clear():
    open("expenses.csv", "w").close()
    return redirect("/entry")

# تحميل ملف CSV
@app.route("/download")
def download():
    return send_file("expenses.csv", as_attachment=True)

# صفحة التحليل بالرسم البياني
@app.route("/analysis")
def analysis():
    category_totals = defaultdict(float)
    try:
        with open("expenses.csv", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file, fieldnames=["item", "amount", "category", "date"])
            for row in reader:
                category_totals[row["category"]] += float(row["amount"])
    except FileNotFoundError:
        pass

    return render_template("analysis.html", category_data=category_totals)

if __name__ == "__main__":
    app.run(debug=True)
