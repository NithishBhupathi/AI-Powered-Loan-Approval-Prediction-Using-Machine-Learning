from database import db


class User(db.Model):

    __tablename__ = "Users"

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(100), nullable=False)

    email = db.Column(db.String(100), unique=True, nullable=False)

    phone = db.Column(db.String(20), nullable=False)

    age = db.Column(db.Integer)

    gender = db.Column(db.String(20))

    occupation = db.Column(db.String(100))

    location = db.Column(db.String(150))

    profile_image = db.Column(db.String(255))