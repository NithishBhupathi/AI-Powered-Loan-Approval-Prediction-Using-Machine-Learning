from flask import Flask, render_template

from database import db
from config import CONNECTION_STRING

from routes.auth import auth
from routes.loan import loan
from routes.dashboard import dashboard
from routes.profile import profile
import os

app = Flask(__name__)

app.secret_key = "LoanApprovalSecretKey123"

app.config["SQLALCHEMY_DATABASE_URI"] = CONNECTION_STRING
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["UPLOAD_FOLDER"] = os.path.join("static", "uploads")
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}

db.init_app(app)

app.register_blueprint(auth)
app.register_blueprint(loan)
app.register_blueprint(dashboard)
app.register_blueprint(profile)

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()   # Creates SQLite tables automatically

    app.run(debug=True)