from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import session
from flask import flash

from database import db
from models.loan_application import LoanApplication
from ml.predict import predict_loan

loan = Blueprint("loan", __name__)


@loan.route("/applyloan", methods=["GET", "POST"])
def applyloan():

    if "user_id" not in session:
        flash("Please login first.")
        return redirect("/login")

    if request.method == "POST":

        form_data = {

            "no_of_dependents": int(request.form["no_of_dependents"]),

            "education": request.form["education"],

            "self_employed": request.form["self_employed"],

            "income_annum": int(request.form["income_annum"]),

            "loan_amount": int(request.form["loan_amount"]),

            "loan_term": int(request.form["loan_term"]),

            "cibil_score": int(request.form["cibil_score"]),

            "residential_assets_value": int(request.form["residential_assets_value"]),

            "commercial_assets_value": int(request.form["commercial_assets_value"]),

            "luxury_assets_value": int(request.form["luxury_assets_value"]),

            "bank_asset_value": int(request.form["bank_asset_value"])

        }

        prediction, approved_probability, rejected_probability = predict_loan(form_data)
        application = LoanApplication(

            user_id=session["user_id"],

            no_of_dependents=form_data["no_of_dependents"],

            education=form_data["education"],

            self_employed=form_data["self_employed"],

            income_annum=form_data["income_annum"],

            loan_amount=form_data["loan_amount"],

            loan_term=form_data["loan_term"],

            cibil_score=form_data["cibil_score"],

            residential_assets_value=form_data["residential_assets_value"],

            commercial_assets_value=form_data["commercial_assets_value"],

            luxury_assets_value=form_data["luxury_assets_value"],

            bank_asset_value=form_data["bank_asset_value"],

            prediction_result=prediction,

            prediction_probability=approved_probability
        )

        db.session.add(application)

        db.session.commit()

        return render_template(

           "prediction_result.html",

            prediction=prediction,

            approved_probability=approved_probability,

            rejected_probability=rejected_probability

           )

    return render_template("applyloan.html")


@loan.route("/history")
def history():

    if "user_id" not in session:
        return redirect("/login")

    applications = LoanApplication.query.filter_by(
        user_id=session["user_id"]
    ).order_by(
        LoanApplication.application_id.desc()
    ).all()

    return render_template(
        "history.html",
        applications=applications
    )