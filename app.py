from flask import Flask, render_template, request, redirect, flash
import mysql.connector
import json
from flask_mail import Mail, Message

app = Flask(__name__)
app.secret_key = "secret123"

app = Flask(__name__)
app.secret_key = "secret123"

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True

app.config['MAIL_USERNAME'] = 'neuromedix2026@gmail.com'
app.config['MAIL_PASSWORD'] = 'kmvk ujdh kdsd rpye'
app.config['MAIL_MAX_EMAILS'] = None
app.config['MAIL_SUPPRESS_SEND'] = False

mail = Mail(app)

# ---------------- DB CONNECTION ----------------
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="neuromedix",
    port=4306
)

cursor = db.cursor()

# ---------------- ROUTES ----------------

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/events')
def events():
    return render_template('events.html')

@app.route('/register')
def register():
    return render_template('register.html')


@app.route('/submit', methods=['POST'])
def submit():

    # EVENT
    event = request.form['event']
    team_name = request.form['team_name']

    # TEAM LEAD
    lead_name = request.form['lead_name']
    lead_college = request.form['lead_college']
    lead_reg = request.form['lead_reg']
    lead_email = request.form['lead_email']
    lead_phone = request.form['lead_phone']
    lead_degree = request.form['lead_degree']

    # MEMBER 2
    m2_name = request.form['m2_name']
    m2_college = request.form['m2_college']
    m2_reg = request.form['m2_reg']
    m2_email = request.form['m2_email']
    m2_phone = request.form['m2_phone']
    m2_degree = request.form['m2_degree']

    # MEMBER 3
    m3_name = request.form.get('m3_name')
    m3_college = request.form.get('m3_college')
    m3_reg = request.form.get('m3_reg')
    m3_email = request.form.get('m3_email')
    m3_phone = request.form.get('m3_phone')
    m3_degree = request.form.get('m3_degree')

    # MEMBER 4
    m4_name = request.form.get('m4_name')
    m4_college = request.form.get('m4_college')
    m4_reg = request.form.get('m4_reg')
    m4_email = request.form.get('m4_email')
    m4_phone = request.form.get('m4_phone')
    m4_degree = request.form.get('m4_degree')

    query = """
    INSERT INTO registrations (
        event, team_name,

        lead_name, lead_college, lead_reg,
        lead_email, lead_phone, lead_degree,

        m2_name, m2_college, m2_reg,
        m2_email, m2_phone, m2_degree,

        m3_name, m3_college, m3_reg,
        m3_email, m3_phone, m3_degree,

        m4_name, m4_college, m4_reg,
        m4_email, m4_phone, m4_degree

    ) VALUES (
        %s,%s,

        %s,%s,%s,
        %s,%s,%s,

        %s,%s,%s,
        %s,%s,%s,

        %s,%s,%s,
        %s,%s,%s,

        %s,%s,%s,
        %s,%s,%s
    )
    """

    values = (
        event, team_name,

        lead_name, lead_college, lead_reg,
        lead_email, lead_phone, lead_degree,

        m2_name, m2_college, m2_reg,
        m2_email, m2_phone, m2_degree,

        m3_name, m3_college, m3_reg,
        m3_email, m3_phone, m3_degree,

        m4_name, m4_college, m4_reg,
        m4_email, m4_phone, m4_degree
    )

    cursor.execute(
    "SELECT * FROM registrations WHERE team_name=%s",
    (team_name,)
)
    if cursor.fetchone():
        return "Team Name already exists!"
    cursor.execute(
    "SELECT * FROM registrations WHERE lead_email=%s",
    (lead_email,)
)
    if cursor.fetchone():
        return "Email already registered!"
    cursor.execute(
    "SELECT * FROM registrations WHERE lead_phone=%s",
    (lead_phone,)
)
    if cursor.fetchone():
        return "Phone Number already registered!"
    

    cursor.execute(query, values)
    db.commit()

    # SEND MAIL
    try:

        msg = Message(
            subject="Neuromedix Registration Successful",
            sender=app.config['MAIL_USERNAME'],
            recipients=[lead_email]
        )

        msg.html = f"""
<!DOCTYPE html>
<html>
<head>
<style>
body {{
    font-family: Arial, sans-serif;
    background: #f4f7fb;
    padding: 20px;
}}

.container {{
    max-width: 700px;
    margin: auto;
    background: white;
    border-radius: 12px;
    overflow: hidden;
    box-shadow: 0 5px 20px rgba(0,0,0,0.1);
}}

.header {{
    background: linear-gradient(90deg,#00eaff,#ff00cc);
    color: white;
    padding: 25px;
    text-align: center;
}}

.content {{
    padding: 30px;
}}

.details {{
    background: #f8f9fc;
    padding: 15px;
    border-radius: 10px;
    margin: 15px 0;
}}

.footer {{
    text-align: center;
    padding: 20px;
    color: #666;
}}
</style>
</head>

<body>

<div class="container">

<div class="header">
    <h1>Neuromedix 2026</h1>
    <p>Registration Confirmation</p>
</div>

<div class="content">

<h2>Hello {lead_name},</h2>

<p>
Your registration for <b>Neuromedix 2026</b> has been successfully completed.
</p>

<div class="details">

<h3>Event Details</h3>

<p><b>Event:</b> {event}</p>
<p><b>Team Name:</b> {team_name}</p>

</div>

<div class="details">

<h3>Team Lead</h3>

<p><b>Name:</b> {lead_name}</p>
<p><b>College:</b> {lead_college}</p>
<p><b>Register No:</b> {lead_reg}</p>
<p><b>Email:</b> {lead_email}</p>
<p><b>Phone:</b> {lead_phone}</p>

</div>

<div class="details">

<h3>Team Members</h3>

<p><b>Member 2:</b> {m2_name} ({m2_college})</p>

{"<p><b>Member 3:</b> " + str(m3_name) + " (" + str(m3_college) + ")</p>" if m3_name else ""}

{"<p><b>Member 4:</b> " + str(m4_name) + " (" + str(m4_college) + ")</p>" if m4_name else ""}

</div>

<p>
Please keep this email for future reference.
</p>

<p>
We look forward to seeing you at <b>Neuromedix 2026</b>.
</p>

</div>

<div class="footer">

<p>
Department of Medical Electronics<br>
SIMATS Engineering
</p>

<p>
Neuromedix 2026 Team
</p>

</div>

</div>

</body>
</html>
"""
        mail.send(msg)

    except Exception as e:
        print("Mail Error:", e)


    return render_template('success.html')

# ---------------- RUN ----------------
if __name__ == '__main__':
    app.run(debug=True)