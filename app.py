from flask import Flask,render_template
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///attendance.db'
app.config['SQLALCHEMY_TRACK_MODIFICATION']=False
db=SQLAlchemy(app)

class Attendance(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    student_name=db.Column(db.String(100),nullable=False)
    roll_no=db.Column(db.String(100),nullable=False)
    date=db.Column(db.DateTime, default=datetime.utcnow)
    status=db.Column(db.String(10),nullable=False)

@app.rpute('/')
def index():
    return render_template('index.html')

@app.route('/add')
def add_record():
    return render_template('index.html')
@app.route('/delete')
def delete_record():
    return render_template()

if __name__=="__main":
    with app.app_context():
        db.create_all()
    app.run