from flask import Flask, render_template, abort

app = Flask(__name__)

MENU = {
    "cappuccino": {
        "name": "Капучино",
        "price": 180,
        "volume": "250 мл",
        "composition": "Эспрессо, взбитое молоко, молочная пенка"
    },
    "cocoa": {
        "name": "Какао",
        "price": 150,
        "volume": "300 мл",
        "composition": "Какао-порошок, горячее молоко, сахар"
    }
}

@app.route("/")
def index():
    return render_template("index.html", menu=MENU)

@app.route("/drink/<drink_id>")
def drink_detail(drink_id):
    drink = MENU.get(drink_id)
    if not drink:
        abort(404)
    return render_template("drink.html", drink=drink)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
