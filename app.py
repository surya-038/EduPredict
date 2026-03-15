"""
Student Performance Prediction System
======================================
Flask backend with Logistic Regression ML model.
Run with: python app.py
"""

from flask import Flask, render_template, request, jsonify
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

app = Flask(__name__)

# ─────────────────────────────────────────────
# TRAIN LOGISTIC REGRESSION MODEL ON STARTUP
# ─────────────────────────────────────────────
# Sample training data: [Attendance (%), Midterm Score]
X_train = np.array([
    [95, 88], [90, 82], [85, 78], [80, 70], [75, 65],
    [70, 60], [65, 55], [60, 50], [55, 45], [50, 40],
    [92, 91], [88, 84], [83, 76], [78, 68], [73, 62],
    [68, 58], [63, 52], [58, 47], [53, 43], [48, 38],
    [45, 35], [40, 30], [35, 28], [30, 25], [25, 20],
    [97, 95], [93, 89], [87, 80], [82, 72], [77, 66],
    [72, 61], [67, 57], [62, 51], [57, 46], [52, 42],
    [47, 37], [42, 33], [37, 29], [32, 26], [27, 22],
])

# Labels: 1 = Pass, 0 = Fail
# Rule: attendance >= 65 AND midterm >= 50 → Pass
y_train = np.array([
    1, 1, 1, 1, 1,
    1, 1, 0, 0, 0,
    1, 1, 1, 1, 1,
    1, 1, 0, 0, 0,
    0, 0, 0, 0, 0,
    1, 1, 1, 1, 1,
    1, 1, 0, 0, 0,
    0, 0, 0, 0, 0,
])

# Scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_train)

# Train model
model = LogisticRegression(random_state=42)
model.fit(X_scaled, y_train)

print("✅ ML Model trained successfully!")

# ─────────────────────────────────────────────
# EMAIL ALERT FUNCTION
# ─────────────────────────────────────────────
def send_email_alert(recipient_email, student_name, attendance, midterm_score):
    """
    Send an HTML email alert when a student is predicted to fail.
    Configure SENDER_EMAIL and SENDER_PASSWORD with your Gmail credentials.
    Enable 'App Passwords' in your Google account for this to work.
    """
    SENDER_EMAIL = "eswarahariprasad@gmail.com"       # ← Replace with your Gmail
    SENDER_PASSWORD = "jduslvrivkpopesh"        # ← Replace with App Password

    subject = f"⚠️ Academic Risk Alert: {student_name}"

    html_body = f"""
    <html>
    <body style="font-family: Arial, sans-serif; background: #f4f4f4; padding: 20px;">
      <div style="max-width: 600px; margin: auto; background: white; border-radius: 12px;
                  box-shadow: 0 4px 20px rgba(0,0,0,0.1); overflow: hidden;">
        <div style="background: linear-gradient(135deg, #e74c3c, #c0392b); padding: 30px; text-align: center;">
          <h1 style="color: white; margin: 0;">⚠️ Academic Risk Alert</h1>
          <p style="color: rgba(255,255,255,0.85); margin: 8px 0 0;">Student Performance Prediction System</p>
        </div>
        <div style="padding: 30px;">
          <p style="font-size: 16px; color: #333;">
            Our ML system has flagged <strong>{student_name}</strong> as being at risk of failing
            based on current academic indicators.
          </p>
          <table style="width: 100%; border-collapse: collapse; margin: 20px 0;">
            <tr style="background: #ffeaea;">
              <td style="padding: 12px 16px; font-weight: bold; color: #555;">Student Name</td>
              <td style="padding: 12px 16px; color: #333;">{student_name}</td>
            </tr>
            <tr>
              <td style="padding: 12px 16px; font-weight: bold; color: #555;">Attendance</td>
              <td style="padding: 12px 16px; color: #e74c3c;">{attendance}%</td>
            </tr>
            <tr style="background: #ffeaea;">
              <td style="padding: 12px 16px; font-weight: bold; color: #555;">Midterm Score</td>
              <td style="padding: 12px 16px; color: #e74c3c;">{midterm_score}/100</td>
            </tr>
            <tr>
              <td style="padding: 12px 16px; font-weight: bold; color: #555;">Prediction</td>
              <td style="padding: 12px 16px; color: #e74c3c; font-weight: bold;">❌ FAIL (High Risk)</td>
            </tr>
          </table>
          <div style="background: #fff3cd; border-left: 4px solid #ffc107; padding: 16px; border-radius: 6px;">
            <strong>⚠️ Recommended Actions:</strong>
            <ul style="margin: 8px 0 0; padding-left: 20px; color: #555;">
              <li>Schedule a meeting with the student</li>
              <li>Review attendance records</li>
              <li>Provide additional academic support</li>
              <li>Notify parents/guardians if needed</li>
            </ul>
          </div>
          <p style="color: #888; font-size: 13px; margin-top: 24px; text-align: center;">
            This alert was generated automatically by the Student Performance Prediction System.
          </p>
        </div>
      </div>
    </body>
    </html>
    """

    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = SENDER_EMAIL
        msg["To"] = recipient_email
        msg.attach(MIMEText(html_body, "html"))

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.sendmail(SENDER_EMAIL, recipient_email, msg.as_string())

        print(f"📧 Alert email sent to {recipient_email}")
        return True
    except Exception as e:
        print(f"⚠️ Email failed: {e}")
        return False


# ─────────────────────────────────────────────
# ROUTES
# ─────────────────────────────────────────────

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/predictor")
def predictor():
    return render_template("predictor.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/predict", methods=["POST"])
def predict():
    """
    ML Prediction API
    Accepts JSON: { name, student_id, email, attendance, midterm_score }
    Returns JSON: { prediction, probability, email_sent }
    """
    try:
        data = request.get_json()

        name = data.get("name", "Unknown")
        student_id = data.get("student_id", "N/A")
        email = data.get("email", "")
        attendance = float(data.get("attendance", 0))
        midterm = float(data.get("midterm_score", 0))

        # Validate inputs
        if not (0 <= attendance <= 100):
            return jsonify({"error": "Attendance must be between 0 and 100"}), 400
        if not (0 <= midterm <= 100):
            return jsonify({"error": "Midterm score must be between 0 and 100"}), 400

        # Scale and predict
        features = scaler.transform([[attendance, midterm]])
        prediction = model.predict(features)[0]
        probability = model.predict_proba(features)[0]

        result = "Pass" if prediction == 1 else "Fail"
        pass_prob = round(float(probability[1]) * 100, 1)
        fail_prob = round(float(probability[0]) * 100, 1)

        email_sent = False
        # Send alert email if student is predicted to fail
        if prediction == 0 and email:
            email_sent = send_email_alert(email, name, attendance, midterm)

        return jsonify({
            "prediction": result,
            "pass_probability": pass_prob,
            "fail_probability": fail_prob,
            "student_name": name,
            "student_id": student_id,
            "attendance": attendance,
            "midterm_score": midterm,
            "email_sent": email_sent
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ─────────────────────────────────────────────
# CONTACT FORM ROUTE
# ─────────────────────────────────────────────

@app.route("/contact/submit", methods=["POST"])
def contact_submit():
    data = request.get_json()
    # In a real project, you'd save this to a database or send an email
    print(f"📩 Contact form: {data.get('name')} - {data.get('email')}: {data.get('message')}")
    return jsonify({"success": True, "message": "Message received! We'll get back to you soon."})


if __name__ == "__main__":
    print("🚀 Starting Student Performance Prediction System...")
    print("📍 Open: http://127.0.0.1:5000")
    app.run(debug=True)
