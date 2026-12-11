from flask import Flask, request, redirect, url_for, session, render_template_string

app = Flask(__name__)

# For this learning demo only. Change this before deploying a real website.
app.secret_key = "change-this-demo-secret-key"

# Demo login details (not for a real/secure account system).
DEMO_USERNAME = "admin"
DEMO_PASSWORD = "hello123"

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My Login Page</title>
    <style>
        * { box-sizing: border-box; }
        body {
            margin: 0;
            min-height: 100vh;
            display: grid;
            place-items: center;
            padding: 24px;
            font-family: Arial, sans-serif;
            color: #f7f5ff;
            background: radial-gradient(circle at top right, #45327c, #151326 45%, #0b0b14);
        }
        .card {
            width: 100%;
            max-width: 390px;
            padding: 36px;
            border: 1px solid rgba(255,255,255,.15);
            border-radius: 20px;
            background: rgba(255,255,255,.08);
            box-shadow: 0 20px 60px rgba(0,0,0,.35);
        }
        h1 { margin: 0 0 8px; font-size: 30px; }
        .subtitle { margin: 0 0 28px; color: #c4bfd8; }
        label { display: block; margin: 16px 0 8px; font-size: 14px; }
        input {
            width: 100%;
            padding: 13px 14px;
            border: 1px solid #51496c;
            border-radius: 10px;
            color: white;
            background: #171528;
            font-size: 15px;
        }
        input:focus { outline: 2px solid #a78bfa; border-color: transparent; }
        button, .logout {
            display: block;
            width: 100%;
            margin-top: 22px;
            padding: 13px;
            border: 0;
            border-radius: 10px;
            color: #171126;
            background: #b9a2ff;
            font-size: 16px;
            font-weight: bold;
            text-align: center;
            text-decoration: none;
            cursor: pointer;
        }
        button:hover, .logout:hover { background: #cbbaff; }
        .message {
            margin: 16px 0 0;
            padding: 11px;
            border-radius: 9px;
            color: #ffd5d5;
            background: rgba(255, 90, 90, .13);
            font-size: 14px;
        }
        .hint { margin-top: 22px; color: #c4bfd8; font-size: 13px; line-height: 1.6; }
        .welcome { color: #d8cffd; line-height: 1.6; }
    </style>
</head>
<body>
    <main class="card">
        {% if logged_in %}
            <h1>You're logged in! 🎉</h1>
            <p class="welcome">Welcome, {{ username }}. Your demo login page is working.</p>
            <a class="logout" href="{{ url_for('logout') }}">Log out</a>
        {% else %}
            <h1>Welcome back</h1>
            <p class="subtitle">Sign in to continue</p>
            <form method="POST" action="{{ url_for('login') }}">
                <label for="username">Username</label>
                <input id="username" name="username" type="text"
                       placeholder="Enter your username" required>

                <label for="password">Password</label>
                <input id="password" name="password" type="password"
                       placeholder="Enter your password" required>

                <button type="submit">Log in</button>
            </form>
            {% if error %}
                <p class="message">{{ error }}</p>
            {% endif %}
            <p class="hint">
                Demo username: <strong>admin</strong><br>
                Demo password: <strong>hello123</strong>
            </p>
        {% endif %}
    </main>
</body>
</html>
"""

@app.route("/", methods=["GET"])
def home():
    return render_template_string(
        PAGE,
        logged_in=session.get("logged_in", False),
        username=session.get("username", ""),
        error=None
    )

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")

    if username == DEMO_USERNAME and password == DEMO_PASSWORD:
        session["logged_in"] = True
        session["username"] = username
        return redirect(url_for("home"))

    return render_template_string(
        PAGE,
        logged_in=False,
        username="",
        error="That username or password is incorrect. Please try again."
    ), 401

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))

if __name__ == "__main__":
    # Open http://127.0.0.1:5000 in your browser after starting the app.
    app.run(debug=True)
