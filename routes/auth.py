from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import session
from flask import flash

from database import db
from models.user import User

auth = Blueprint("auth", __name__)


# ----------------------------
# SIGNIN
# ----------------------------
@auth.route("/signin", methods=["GET", "POST"])
def signin():

    if request.method == "POST":

        email = request.form["email"].strip().lower()
        phone = request.form["phone"].strip()

        user = User.query.filter_by(email=email).first()

        if user:

            if user.phone == phone:

                session["user_id"] = user.id
                session["username"] = user.username

                #flash("Signin Successful")

                return redirect("/dashboard")

            else:

                flash("Invalid Phone Number")

                return redirect("/signin")

        else:

            flash("Account not found. Please Sign Up first.")

            return redirect("/signup")

    return render_template("login.html", mode="login")


# ----------------------------
# SIGNUP
# ----------------------------
@auth.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":

        username = request.form["username"].strip()
        email = request.form["email"].strip().lower()
        phone = request.form["phone"].strip()

        # Check whether email already exists
        existing_user = User.query.filter_by(email=email).first()

        if existing_user:

            flash("Email already registered. Please Signin.")

            return redirect("/signin")

        new_user = User(

            username=username,
            email=email,
            phone=phone

        )

        db.session.add(new_user)
        db.session.commit()

        flash("Account Created Successfully. Please Sign in.")

        return redirect("/signin")

    return render_template("login.html", mode="signup")


# ----------------------------
# SIGNOUT
# ----------------------------
@auth.route("/signout")
def signout():

    session.clear()

    flash("Signed Out Successfully")

    return redirect("/")