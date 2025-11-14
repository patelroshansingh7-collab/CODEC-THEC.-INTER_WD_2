from flask import Flask, render_template, request, jsonify, send_file
from flask_sqlalchemy import SQLAlchemy
from models import db, Course, User, Enrollment, Assessment, Submission
from utils import generate_certificate_pdf
import os


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'postgresql://postgres:pass@localhost/lmsdb')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


db.init_app(app)


@app.route('/')
def index():
courses = Course.query.all()
return render_template('index.html', courses=courses)


# API: get course details
@app.route('/api/course/<int:course_id>')
def get_course(course_id):
c = Course.query.get_or_404(course_id)
return jsonify(c.to_dict())


# Enroll student
@app.route('/api/enroll', methods=['POST'])
def enroll():
data = request.json
user_id = data['user_id']
course_id = data['course_id']
enrollment = Enrollment(user_id=user_id, course_id=course_id)
db.session.add(enrollment)
db.session.commit()
return jsonify({'status':'ok'})


# Submit assessment
@app.route('/api/submit', methods=['POST'])
def submit():
data = request.json
sub = Submission(user_id=data['user_id'], assessment_id=data['assessment_id'], answers=data.get('answers', {}))
db.session.add(sub)
db.session.commit()
return jsonify({'status':'submitted'})


# Generate certificate (simple PDF)
@app.route('/certificate/<int:enroll_id>')
def certificate(enroll_id):
enroll = Enrollment.query.get_or_404(enroll_id)
pdf_path = generate_certificate_pdf(enroll)
return send_file(pdf_path, as_attachment=True)


if __name__ == '__main__':
app.run(debug=True)