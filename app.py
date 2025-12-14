import os
import json
from flask import Flask, render_template, session, redirect, request, url_for, flash
from devtools_app import devtools_bp, load_links
app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "default_fallback_key")
app.config["SESSION_COOKIE_PATH"] = "/"

app.register_blueprint(devtools_bp)
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123" 
@app.route('/')
def home():
   links = load_links()
   is_admin = session.get("is_admin", False)
   return render_template('index.html', links=links, is_admin=is_admin)
@app.route('/login', methods=["GET", "POST"])
def login():
   if request.method == "POST":
       username = request.form.get("username")
       password = request.form.get("password")
       if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
           session["is_admin"] = True
           return redirect('/')
       else:
           flash("Invalid Login")
   return render_template("login.html")
@app.route('/logout')
def logout():
   session.pop("is_admin", None)
   return redirect('/')
if __name__ == '__main__':
   app.run(host='0.0.0.0', port=3000, debug=True)
