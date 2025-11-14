from flask_sqlalchemy import SQLAlchemy
from datetime import datetime


db = SQLAlchemy()


class User(db.Model):
id = db.Column(db.Integer, primary_key=True)
name = db.Column(db.String(120), nullable=False)
email = db.Column(db.String(120), unique=True, nullable=False)
role = db.Column(db.String(20), default='student')


class Course(db.Model):
id = db.Column(db.Integer, primary_key=True)
title = db.Column(db.String(200), nullable=False)
description = db.Column(db.Text)
instructor_id = db.Column(db.Integer, db.ForeignKey('user.id'))
lessons = db.relationship('Lesson', backref='course')


def to_dict(self):
return {'id':self.id, 'title':self.title, 'description':self.description}


class Lesson(db.Model):
id = db.Column(db.Integer, primary_key=True)
course_id = db.Column(db.Integer, db.ForeignKey('course.id'))
title = db.Column(db.String(200))
video_url = db.Column(db.String(500))


class Enrollment(db.Model):
id = db.Column(db.Integer, primary_key=True)
user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
course_id = db.Column(db.Integer, db.ForeignKey('course.id'))
enrolled_on = db.Column(db.DateTime, default=datetime.utcnow)


class Assessment(db.Model):
id = db.Column(db.Integer, primary_key=True)
course_id = db.Column(db.Integer, db.ForeignKey('course.id'))
title = db.Column(db.String(200))
questions = db.Column(db.JSON) # simple JSON representation of questions


class Submission(db.Model):
id = db.Column(db.Integer, primary_key=True)
user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
assessment_id = db.Column(db.Integer, db.ForeignKey('assessment.id'))
answers = db.Column(db.JSON)
submitted_at = db.Column(db.DateTime, default=datetime.utcnow)