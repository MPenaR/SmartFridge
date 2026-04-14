from flask import Flask, render_template, request, redirect
from tinydb import TinyDB
from datetime import datetime

app = Flask(__name__)

db = TinyDB("fridge.json")
fridge = db.table("fridge")

@app.route("/")
def index():
    items = fridge.all()
    return render_template("index.html", items=items)

@app.route("/add", methods=["POST"])
def add():
    fridge.insert({
        "name": request.form["name"],
        "quantity": int(request.form["quantity"]),
        "expires": request.form["expires"]
    })
    return redirect("/")

@app.route("/delete/<name>")
def delete(name):
    fridge.remove(lambda x: x["name"] == name)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)