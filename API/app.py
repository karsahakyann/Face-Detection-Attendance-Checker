import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from flask import Flask, render_template, request, redirect, url_for, flash, session
import json, torch, numpy as np
from PIL import Image
from facenet_pytorch import MTCNN, InceptionResnetV1
from sqlalchemy import text
from database.database import SessionLocal
import subprocess

app = Flask(__name__)
app.secret_key = 'secret123'
app.config['UPLOAD_FOLDER'] = os.path.join('static', 'uploads')
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
mtcnn = MTCNN(image_size=160, device=device)
model = InceptionResnetV1(pretrained='vggface2').eval().to(device)

def check_embedding_exists(new_embedding, db):
    existing = db.execute(text("SELECT * FROM Embeddings")).mappings().all()
    for row in existing:
        existing_emb = np.array([row[f'component_{i+1}'] for i in range(512)])
        dist = np.linalg.norm(existing_emb - new_embedding)
        if dist < 0.85:
            return True
    return False

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        db = SessionLocal()
        student = db.execute(text("SELECT * FROM Students WHERE email = :email AND aua_id = :aua_id"), {
            'email': email,
            'aua_id': password
        }).fetchone()
        db.close()

        if student:
            return redirect(url_for('profile', student_id=student[0]))
        else:
            flash("❌ Account not found. Please register.", "danger")
            return redirect(url_for('register'))
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    db = SessionLocal()
    majors = db.execute(text("SELECT * FROM Majors")).fetchall()

    if request.method == 'POST':
        full_name = request.form['full_name']
        email = request.form['email']
        gender = request.form['gender']
        aua_id = request.form['aua_id']
        major_id = request.form['major_id']

        student_check = db.execute(text("""
            SELECT * FROM Students 
            WHERE full_name = :full_name OR email = :email OR aua_id = :aua_id
        """), {
            'full_name': full_name,
            'email': email,
            'aua_id': aua_id
        }).fetchone()

        if student_check:
            flash("❌ A student with this full name, email, or AUA ID already exists. Please log in instead.", "danger")
            db.close()
            return render_template('register.html', majors=majors)

        session['form_data'] = {
            'full_name': full_name,
            'email': email,
            'gender': gender,
            'aua_id': aua_id,
            'major_id': major_id
        }

        db.close()
        return redirect(url_for('capture_photos'))

    session.pop('form_data', None)
    return render_template('register.html', majors=majors)

@app.route('/capture_photos')
def capture_photos():
    form_data = session.get('form_data')
    if not form_data:
        flash("⚠️ Session expired. Please register again.", "warning")
        return redirect(url_for('register'))

    image_dir = os.path.join(app.config['UPLOAD_FOLDER'], form_data['aua_id'])
    os.makedirs(image_dir, exist_ok=True)
    subprocess.call([sys.executable, 'camera_capture_register.py', image_dir, form_data['aua_id']])
    return redirect(url_for('check_embeddings'))

@app.route('/check_embeddings')
def check_embeddings():
    form_data = session.get('form_data')
    if not form_data:
        flash("⚠️ Session expired. Please register again.", "warning")
        return redirect(url_for('register'))

    db = SessionLocal()
    embeddings_to_insert = []
    duplicate_found = False
    image_dir = os.path.join(app.config['UPLOAD_FOLDER'], form_data['aua_id'])

    for i in range(1, 4):
        img_path = os.path.join(image_dir, f"{form_data['aua_id']}_{i}.jpg")
        if os.path.exists(img_path):
            img = Image.open(img_path)
            face = mtcnn(img)
            if face is not None:
                emb = model(face.unsqueeze(0).to(device)).detach().cpu().numpy()[0]
                if check_embedding_exists(emb, db):
                    duplicate_found = True
                    break
                embeddings_to_insert.append(emb)

    if duplicate_found:
        db.close()
        session.pop('form_data', None)
        return render_template('redirect_duplicate.html')

    db.execute(text("""
        INSERT INTO Students (full_name, aua_id, gender, email, major_id)
        VALUES (:full_name, :aua_id, :gender, :email, :major_id)
    """), form_data)
    db.commit()

    student_id = db.execute(text("SELECT id FROM Students WHERE aua_id = :aua_id"), {
        'aua_id': form_data['aua_id']
    }).fetchone()[0]

    for emb in embeddings_to_insert:
        cols = ', '.join([f'component_{j+1}' for j in range(512)])
        vals = ', '.join([f":c{j+1}" for j in range(512)])
        params = {f'c{j+1}': float(v) for j, v in enumerate(emb)}
        params['student_id'] = student_id
        db.execute(text(f"INSERT INTO Embeddings (student_id, {cols}) VALUES (:student_id, {vals})"), params)

    db.commit()
    db.close()
    session.pop('form_data', None)
    return render_template('redirect_profile.html', student_id=student_id)

@app.route('/profile')
def profile():
    student_id = request.args.get('student_id')
    if not student_id:
        flash("Missing student ID. Please log in again.", "danger")
        return redirect(url_for('login'))

    db = SessionLocal()
    student = db.execute(text("SELECT * FROM Students WHERE id = :id"), {'id': student_id}).fetchone()
    if not student:
        db.close()
        flash("Student not found.", "danger")
        return redirect(url_for('login'))

    courses = db.execute(text("""
        SELECT c.id, c.course_title FROM Enrollments e
        JOIN Courses c ON c.id = e.course_id
        WHERE e.student_id = :id
    """), {'id': student_id}).fetchall()

    selected_course = request.args.get('selected_course')
    page = int(request.args.get('page', 1))
    per_page = 5
    offset = (page - 1) * per_page

    attendance = []
    total = 0
    if selected_course:
        selected_course = int(selected_course)
        attendance = db.execute(text("""
            SELECT a.date, a.status, c.course_title FROM Attendance a
            JOIN Courses c ON c.id = a.course_id
            WHERE a.student_id = :sid AND c.id = :cid
            ORDER BY a.date DESC LIMIT :limit OFFSET :offset
        """), {'sid': student_id, 'cid': selected_course, 'limit': per_page, 'offset': offset}).fetchall()

        total = db.execute(text("""
            SELECT COUNT(*) FROM Attendance
            WHERE student_id = :sid AND course_id = :cid
        """), {'sid': student_id, 'cid': selected_course}).scalar()

    db.close()
    total_pages = (total + per_page - 1) // per_page if total else 0

    return render_template('profile.html', student=student, courses=courses, attendance=attendance,
                           selected_course=selected_course, page=page, total_pages=total_pages)

@app.route('/logout')
def logout():
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True, port=5001)