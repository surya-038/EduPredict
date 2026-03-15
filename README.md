# 🎓 Student Performance Prediction System

A Machine Learning web application that predicts whether a student will **PASS or FAIL**
based on attendance percentage and midterm score, with an automated email alert system.

---

## 📸 Features

- ✅ **ML Prediction** — Logistic Regression model (Scikit-learn)
- ✅ **Multi-page Website** — Home, Predictor, About, Contact
- ✅ **Modern UI** — Bootstrap 5, responsive design
- ✅ **Email Alerts** — Auto HTML email when Fail is predicted
- ✅ **REST API** — Flask `/predict` JSON endpoint
- ✅ **Probability Scores** — Shows Pass % and Fail %

---

## 🛠️ Tech Stack

| Layer    | Technology               |
|----------|--------------------------|
| Frontend | HTML5, CSS3, Bootstrap 5, JavaScript |
| Backend  | Python, Flask            |
| ML       | Scikit-learn (Logistic Regression), NumPy |
| Email    | Python smtplib (Gmail SMTP) |

---

## 🗂️ Project Structure

```
student-performance/
├── app.py                 # Flask app + ML model + routes
├── requirements.txt       # Python dependencies
├── README.md
├── templates/
│   ├── base.html          # Shared navbar + footer layout
│   ├── home.html          # Landing page
│   ├── predictor.html     # Prediction form
│   ├── about.html         # Project documentation
│   └── contact.html       # Contact form + developer info
└── static/
    ├── css/
    │   └── style.css      # Custom styles
    └── js/
        └── main.js        # Form logic + API calls
```

---

## 🚀 How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the app

```bash
python app.py
```

### 3. Open in browser

```
http://127.0.0.1:5000
```

---

## 📧 Email Alert Setup

To enable email alerts:

1. Open `app.py` and find the `send_email_alert()` function
2. Replace `SENDER_EMAIL` with your Gmail address
3. Replace `SENDER_PASSWORD` with a **Gmail App Password**
   - Go to Google Account → Security → App Passwords
   - Generate a new App Password for "Mail"
4. Make sure 2-Factor Authentication is enabled on your Gmail

---

## 🤖 ML Model

- **Algorithm**: Logistic Regression
- **Features**: Attendance (%), Midterm Score (0–100)
- **Output**: Pass (1) or Fail (0) + probability %
- **Training**: 40 labelled samples, StandardScaler normalization
- **Rule basis**: Attendance ≥ 65% AND Midterm ≥ 50 → Pass

---

## 📡 API Reference

**POST** `/predict`

```json
{
  "name": "Priya Sharma",
  "student_id": "CSE2024001",
  "email": "faculty@college.edu",
  "attendance": 75,
  "midterm_score": 62
}
```

**Response:**
```json
{
  "prediction": "Pass",
  "pass_probability": 88.3,
  "fail_probability": 11.7,
  "student_name": "Priya Sharma",
  "student_id": "CSE2024001",
  "attendance": 75.0,
  "midterm_score": 62.0,
  "email_sent": false
}
```

---

## 👤 Developer

- **Name**: Your Name
- **Email**: your.email@college.edu
- **GitHub**: github.com/yourusername
- **College**: Your College Name

---

*Built as a college mini project demonstrating ML integration in web applications.*
