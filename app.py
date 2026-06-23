from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

items = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    if username == "admin" and password == "1234":
        return redirect(url_for('dashboard'))
    else:
        return "Invalid Login"

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html', items=items)

@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    qty = int(request.form['qty'])
    price = int(request.form['price'])

    items.append({"name": name, "qty": qty, "price": price})

    return redirect(url_for('dashboard'))

@app.route('/sell', methods=['POST'])
def sell():
    name = request.form['name']
    qty = int(request.form['qty'])

    for item in items:
        if item["name"] == name:
            item["qty"] -= qty

    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    app.run(debug=True)