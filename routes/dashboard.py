from flask import Blueprint
from flask import render_template
from flask import session
from flask import redirect

dashboard = Blueprint("dashboard", __name__)

@dashboard.route("/dashboard")
def home_dashboard():

    if "user_id" not in session:
        return redirect("/login")

    return render_template(
        "dashboard.html",
        username=session["username"]
    )