from flask import Flask, render_template, request

# ================= CREATE APP =================

app = Flask(__name__)


# ================= HOME PAGE =================

@app.route('/')
def home():

    return render_template('home.html')


# ================= PACKAGE PAGE =================

@app.route('/packages', methods=['POST'])
def packages():

    destination = request.form['destination']
    checkin = request.form['checkin']
    checkout = request.form['checkout']
    guests = request.form['guests']

    return render_template(
        'packageselection.html',
        destination=destination,
        checkin=checkin,
        checkout=checkout,
        guests=guests
    )


# ================= LOGIN =================

@app.route('/login', methods=['POST'])
def login():

    email = request.form['email']

    return f"""

    <html>

    <body style="font-family:Arial;padding:40px;">

        <h2>Login Successful ✅</h2>

        <h3>Welcome {email}</h3>

        <a href="/">Go To Home</a>

    </body>

    </html>

    """


# ================= SIGNUP =================

@app.route('/signup', methods=['POST'])
def signup():

    name = request.form['name']

    return f"""

    <html>

    <body style="font-family:Arial;padding:40px;">

        <h2>Account Created Successfully ✅</h2>

        <h3>Welcome {name}</h3>

        <a href="/">Go To Home</a>

    </body>

    </html>

    """


# ================= RUN =================

if __name__ == '__main__':

    app.run(debug=True)