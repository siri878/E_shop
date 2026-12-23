from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "welcome to shop"

@app.route("/login")
def login():
    return "Login coming soon"

@app.route("/products")
def products():
    return "Products coming Soon"

@app.route("/Cart")
def cart():
    return "Cart Coming Soon"

if __name__ == "__main__":
    app.run(debug=True)
