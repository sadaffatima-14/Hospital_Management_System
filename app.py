from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] =  'sqlite:///hospital.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password =db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='patient')
    class Patient(db.Model):
        id =db.Column(db.Integer, primary_key=True)
        name = db.Column(db.String(100), nullable=False)
        age = db.Column(db.Integer, nullable=False)
        phone = db.Column(db.String(20), nullable=False)
        medical_history = db.Column(db.Text, nullable=True)
        class Doctor(db.Model):
            id =db.Column(db.Integer, primary_key=True)
            name = db.Column(db.String(100), nullable=False)
            specialization = db.Column(db.String(100), nullable=False)
            consultency_fee = db.Column(db.Float, nullable=False)
            class Appoinment(db.Model):
                id = db.Column(db.Integer, primary_key=True)
                patient_name = db.Column(db.String(100), nullable=False)
                doctor_name = db.Column(db.String(100), nullable=False)
                appointment_date = db.Column(db.String(50), nullable=False)
                appointment_time = db.Column(db.String(50), nullable=False)
                status = db.Column(db.String(20), default='scheduled')
                with app.app_context():
                    db.create_all()
                    @app.route("/")
                    def home():
                        return render_template("index.html")
                    if __name__ == "__main__":
                        app.run(debug=True)