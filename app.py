from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/Collections")
def Collections():
    return render_template("Collections.html")

@app.route("/Wishlist")
def Wishlist():
    return render_template("Wishlist.html")

@app.route("/Payment")
def Payment():
    return render_template("Payment.html")

@app.route("/Cart")
def Cart():
    return render_template("Cart.html")

if __name__ == "__main__":
    app.run(debug=True) 
