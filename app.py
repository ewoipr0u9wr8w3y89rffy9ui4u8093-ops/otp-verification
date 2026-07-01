from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/register')
def register():
    return render_template("register.html")

@app.route('/login')
def login():
    return render_template("login.html")

@app.route('/otp')
def otp():
    return render_template("otp.html")

@app.route('/vote')
def vote():
    return render_template("vote.html")

@app.route('/result')
def result():
    return render_template("result.html")

@app.route('/admin')
def admin():
    return render_template("admin.html")

if __name__ == "__main__":
    app.run(debug=True)