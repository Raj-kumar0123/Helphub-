from flask import Blueprint, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash
from database import get_db_connection
import random, smtplib
from email.message import EmailMessage

auth = Blueprint('auth', __name__)

# -----------------------------------------------------------
# 🔹 SIGNUP with Email OTP Verification
# -----------------------------------------------------------
@auth.route('/signup', methods=['POST'])
def signup():
    try:
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')

        if not name or not email or not password:
            return "Missing fields", 400

        # 🔸 Generate OTP and hash password
        otp = str(random.randint(100000, 999999))
        hashed_password = generate_password_hash(password)

        # 🔸 Database connection
        conn = get_db_connection()
        cur = conn.cursor()

        # Insert user with OTP and is_verified=False
        cur.execute("""INSERT INTO users (name, email, password, otp, is_verified)
                       VALUES (%s, %s, %s, %s, %s)""",
                    (name, email, hashed_password, otp, False))
        conn.commit()
        cur.close()
        conn.close()

        print(f"✅ Signup success for: {email} - OTP generated: {otp}")

        # 🔸 Send OTP email
        try:
            msg = EmailMessage()
            msg['Subject'] = "HelpHub Email Verification OTP"
            msg['From'] = "rajkumarpersonal890@gmail.com"        # <--- Replace with sender Gmail
            msg['To'] = email
            msg.set_content(f"Your HelpHub verification OTP is: {otp}")

            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login("rajkumarpersonal890@gmail.com", "jjftdngqwwychcue")  # <--- Replace with Gmail App Password
                smtp.send_message(msg)

            print(f"📩 OTP email sent successfully to {email}")

        except Exception as e:
            print(f"❌ Failed to send OTP email: {e}")

        # Redirect user to OTP verify page
        return redirect(f'/frontend/verify.html?email={email}')

    except Exception as e:
        print("❌ Signup error:", e)
        return "Signup failed!", 500


# -----------------------------------------------------------
# 🔹 LOGIN (Only if verified)
# -----------------------------------------------------------
@auth.route('/login', methods=['POST'])
def login():
    try:
        email = request.form.get('email')
        password = request.form.get('password')

        conn = get_db_connection()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM users WHERE email=%s", (email,))
        user = cur.fetchone()
        cur.close(); conn.close()

        if not user:
            print("❌ Login failed: User not found")
            return "User not found!", 401

        if not user['is_verified']:
            print("⚠️ Login blocked: Email not verified yet.")
            return "Please verify your email before logging in.", 401

        if not check_password_hash(user['password'], password):
            print("❌ Login failed: Wrong password")
            return "Invalid password!", 401

        session['user'] = user['email']
        print(f"✅ Login success for: {email}")
        return redirect('/frontend/hhhhhh.html')

    except Exception as e:
        print("❌ Login error:", e)
        return "Login failed!", 500



def logout():
    session.pop('user', None)
    return redirect('/frontend/login_signup.html')


@auth.route('/verify_otp', methods=['POST'])
def verify_otp():
    email = request.form.get('email')
    otp_entered = request.form.get('otp')

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT otp FROM users WHERE email=%s", (email,))
    row = cur.fetchone()

    if row and otp_entered == row[0]:
        cur.execute("UPDATE users SET is_verified=%s WHERE email=%s", (True, email))
        conn.commit()
        cur.close(); conn.close()
        print(f"✅ OTP verified for {email}")
        return redirect('/frontend/login_signup.html')
    else:
        cur.close(); conn.close()
        print(f"❌ Wrong OTP for {email}")
        return "Invalid or expired OTP. Please try again.", 401