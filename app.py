from flask import Flask, redirect, url_for, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return "default value"

@app.route('/fun_name')
def fun_name():
    return "hi fun_name"

@app.route('/<name>')
def name(name):
    return name

@app.route('/using_redirect')
def using_redirect():
    return redirect('/')

@app.route('/final')
def final():
    return redirect(url_for("fun_name"))

@app.route('/next')
def next_page():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)