from database import db

class LoanApplication(db.Model):

    __tablename__ = "LoanApplications"

    application_id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, nullable=False)

    no_of_dependents = db.Column(db.Integer, nullable=False)

    education = db.Column(db.String(30), nullable=False)

    self_employed = db.Column(db.String(10), nullable=False)

    income_annum = db.Column(db.BigInteger, nullable=False)

    loan_amount = db.Column(db.BigInteger, nullable=False)

    loan_term = db.Column(db.Integer, nullable=False)

    cibil_score = db.Column(db.Integer, nullable=False)

    residential_assets_value = db.Column(db.BigInteger, nullable=False)

    commercial_assets_value = db.Column(db.BigInteger, nullable=False)

    luxury_assets_value = db.Column(db.BigInteger, nullable=False)

    bank_asset_value = db.Column(db.BigInteger, nullable=False)

    prediction_result = db.Column(db.String(20))

    prediction_probability = db.Column(db.Float)

    created_at = db.Column(
    db.DateTime,
    server_default=db.func.now()
)