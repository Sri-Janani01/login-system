from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
from database import init_db, get_db
import os

app = Flask(__name__)
app.secret_key = 'cybersecurity-secret-key-2026'

init_db()

MAX_ATTEMPTS = 3

# ── Register ──────────────────────────────────────────────────────────────

@app.route('/register', methods=['GET', 'POST'])
def register():
    error = None
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password'].strip()

        if not username or not password:
            error = 'Please fill in all fields'
        elif len(password) < 6:
            error = 'Password must be at least 6 characters'
        else:
            db = get_db()
            existing = db.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
            if existing:
                error = 'Username already exists'
            else:
                password_hash = generate_password_hash(password)
                db.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)',
                           (username, password_hash))
                db.commit()
                db.close()
                return redirect(url_for('login'))

    return render_template('register.html', error=error)

# ── Login ─────────────────────────────────────────────────────────────────

@app.route('/', methods=['GET', 'POST'])
@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password'].strip()

        db = get_db()
        user = db.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()

        if not user:
            error = 'Invalid username or password'
        elif user['is_locked']:
            error = '🔒 Account locked — too many failed attempts'
        elif not check_password_hash(user['password_hash'], password):
            # Wrong password — increment failed attempts
            new_attempts = user['failed_attempts'] + 1
            is_locked = 1 if new_attempts >= MAX_ATTEMPTS else 0
            db.execute('UPDATE users SET failed_attempts = ?, is_locked = ? WHERE username = ?',
                       (new_attempts, is_locked, username))
            db.commit()

            remaining = MAX_ATTEMPTS - new_attempts
            if is_locked:
                error = '🔒 Account locked — too many failed attempts'
            else:
                error = f'Wrong password — {remaining} attempt(s) remaining'
        else:
            # Correct login — reset failed attempts
            db.execute('UPDATE users SET failed_attempts = 0 WHERE username = ?', (username,))
            db.commit()
            db.close()
            session['username'] = username
            return redirect(url_for('dashboard'))

        db.close()

    return render_template('login.html', error=error)

# ── Dashboard ─────────────────────────────────────────────────────────────

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html', username=session['username'])

# ── Logout ────────────────────────────────────────────────────────────────

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=int(os.environ.get('PORT', 5002)))