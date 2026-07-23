from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import session
from flask import flash
from werkzeug.utils import secure_filename
from models.loan_application import LoanApplication

import os

from models.user import User
from database import db
from flask import current_app

profile = Blueprint("profile", __name__)


# ----------------------------
# View Profile
# ----------------------------
@profile.route("/profile")
def user_profile():

    if "user_id" not in session:
        return redirect("/signin")

    user = User.query.get(session["user_id"])

    applications = LoanApplication.query.filter_by(
        user_id=user.id
    ).all()

    total_applications = len(applications)

    approved = sum(
        1 for app in applications
        if app.prediction_result
        and app.prediction_result.strip() == "Approved"
    )

    rejected = sum(
        1 for app in applications
        if app.prediction_result
        and app.prediction_result.strip() == "Rejected"
    )

    approval_rate = 0

    if total_applications > 0:
        approval_rate = round(
            (approved / total_applications) * 100,
            2
        )

    last_application = None

    if applications:
        last_application = applications[-1]

    return render_template(

        "profile.html",

        user=user,

        total_applications=total_applications,

        approved=approved,

        rejected=rejected,

        approval_rate=approval_rate,

        last_application=last_application

    )


# ----------------------------
# Edit Profile
# ----------------------------
@profile.route("/edit-profile", methods=["GET", "POST"])
def edit_profile():

    if "user_id" not in session:
        return redirect("/signin")

    user = User.query.get(session["user_id"])

    if request.method == "POST":

        user.username = request.form["username"].strip()
        user.phone = request.form["phone"].strip()

        age = request.form["age"]

        if age:
            user.age = int(age)
        else:
            user.age = None

        user.gender = request.form["gender"]
        user.occupation = request.form["occupation"].strip()
        user.location = request.form["location"].strip()

        # -----------------------
        # Profile Image Upload
        # -----------------------

        image = request.files.get("profile_image")

        if image and image.filename != "":

            extension = image.filename.rsplit(".", 1)[1].lower()

            if extension in ["jpg", "jpeg", "png"]:

                filename = f"{user.id}.{extension}"

                image.save(
                    os.path.join(
                        current_app.config["UPLOAD_FOLDER"],
                        filename
                    )
                )

                user.profile_image = filename

            else:

                flash("Only JPG, JPEG and PNG images are allowed.")

                return redirect("/edit-profile")

        db.session.commit()
        #flash("Profile Updated Successfully.")
        return redirect("/profile")
        

    return render_template(
        "edit_profile.html",
        user=user
    )