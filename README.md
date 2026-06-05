# 🔐 Login System with Brute Force Protection

> A secure web-based login system built with Python and Flask — featuring password hashing, session management, and brute force attack protection.

[![Status](https://img.shields.io/badge/status-active-brightgreen)](https://github.com/Sri-Janani01/login-system)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![License](https://img.shields.io/badge/license-MIT-green)](./LICENSE)

**📁 Repository:** [github.com/Sri-Janani01/login-system](https://github.com/Sri-Janani01/login-system)   **🔗 Live Demo:** [login-system-ad5b.onrender.com](https://login-system-ad5b.onrender.com)

---

## ✨ Features

- **User Registration** — create an account with username and password
- **Secure Login** — authenticate with hashed password verification
- **Brute Force Protection** — account locked after 3 failed login attempts
- **Password Hashing** — passwords never stored as plain text (Werkzeug)
- **Session Management** — stay logged in across pages
- **Clean Dark UI** — minimal, professional interface

---

## 🛡️ Security Concepts Demonstrated

| Concept | Implementation |
|---------|---------------|
| Password Hashing | Werkzeug `generate_password_hash` |
| Brute Force Protection | Account lock after 3 failed attempts |
| Session Management | Flask sessions with secret key |
| SQL Injection Prevention | Parameterised queries |
| Input Validation | Server-side validation on all inputs |

---

## 🛠 Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | Python 3, Flask, SQLite |
| Security | Werkzeug password hashing |
| Frontend | HTML5, CSS3 |
| Database | SQLite |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- pip

### Installation

```bash
# 1. Clone the repo
git clone https://github.com/Sri-Janani01/login-system.git
cd login-system

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python app.py
# → Running on http://localhost:5002
```

---

## 🗺 How It Works

1. User registers with a username and password
2. Password is hashed using Werkzeug before storing in database
3. On login, entered password is compared against the hash
4. Wrong password increments failed attempt counter
5. After 3 failed attempts the account is locked
6. Correct login resets the counter and creates a session

---

## 📁 Project Structure
login-system/
├── app.py          # Flask routes & logic
├── database.py     # SQLite setup & helpers
├── requirements.txt
└── templates/
├── login.html      # Login page
├── register.html   # Register page
└── dashboard.html  # Protected dashboard
---

## 🗺 Roadmap

- [ ] Password reset via email
- [ ] Two-factor authentication (2FA)
- [ ] Admin panel to unlock accounts
- [ ] Login attempt logs
- [ ] JWT token authentication

---

## 👩‍💻 Author

**Sri Janani** — [github.com/Sri-Janani01](https://github.com/Sri-Janani01)

---

## 📄 License

MIT — feel free to use and modify.
