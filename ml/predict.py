import pandas as pd
import joblib

pipeline = joblib.load("ml/loan_pipeline.pkl")


def predict_loan(data):

    input_df = pd.DataFrame([data])

    prediction = pipeline.predict(input_df)[0].strip()

    probabilities = pipeline.predict_proba(input_df)[0]

    classes = [cls.strip() for cls in pipeline.classes_]

    probability_dict = dict(zip(classes, probabilities))

    approved_probability = round(probability_dict["Approved"] * 100, 2)

    rejected_probability = round(probability_dict["Rejected"] * 100, 2)

    return prediction, approved_probability, rejected_probability