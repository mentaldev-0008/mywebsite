from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def form():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    partner_name = request.form['partner_name']
    your_name = request.form['your_name']
    gmail = request.form['gmail']
    phone = request.form['phone']

    with open("data.txt", "a") as f:
        f.write(f"Partner Name: {partner_name}, Your Name: {your_name}, Gmail: {gmail}, Phone: {phone}\n")

    return "Form Submitted Successfully!"

app.run(host='0.0.0.0', port=5000)
