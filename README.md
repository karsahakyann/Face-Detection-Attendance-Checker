# Face Recognition Attendance System

This project implements a facial recognition-based attendance system using live webcam input and various face detection techniques. It supports a MySQL backend and uses deep learning for face embedding and comparison.

---

## Project Structure

```
├── API/                                # Flask API and web interface
│   ├── app.py                          # Main Flask app (routes for login/register)
│   ├── api_helper.py                   # Utility functions (e.g., DB helpers)
│   ├── camera_capture_register.py      # Webcam capture logic for registration
│   ├── static/                         # Static assets (CSS, JS, images)
│   └── templates/                      # HTML templates for the frontend
│       ├── base.html                   # Common layout file
│       ├── login.html                  # User login page
│       ├── profile.html                # Student profile & attendance page
│       ├── camera_register.html        # Webcam UI for photo capture
│       ├── register.html               # User input form (fullname, AUA ID, etc.)
│       ├── redirect_profile.html       # Redirect after successful registration
│       └── redirect_duplicate.html     # Shown if face already exists in DB
├── database/                           # All database-related logic and scripts
│   ├── __init__.py
│   ├── Data.xlsx                       # Excel file with data
│   ├── data_generation.py              # Generates student fullnames, aua_id and emails for testing
│   ├── data_insertion.py               # Inserts Excel data into database
│   ├── database.py                     # DB connection config (SQLAlchemy + MySQL)
│   ├── models.py                       # ORM models for Students, Courses, etc.
│   └── embedding_extraction.py         # Extracts and stores 512D face embeddings
├── SQL/                                # SQL scripts for database setup
│   ├── table_creation.sql              # Schema creation script
│   └── insertion.sql                   # Initial data insertion
├── Dataset/                            # Raw student image dataset
├── rec_dataset/                        # Face dataset for recognition
├── camera_test_better.py              # Optimized script for webcam + attendance
├── cosine_distance_vgg.py             # Uses cosine distance for face matching
├── dlib_cnn_detect.py                 # Dlib CNN-based face detection
├── dlib_hog_detect.py                 # Dlib HOG-based face detection
├── embedding_facenet.py               # Generates embeddings using FaceNet
├── euclidean_distance_vgg.py          # Uses Euclidean distance for face matching
├── mtcnn_detect.py                    # MTCNN-based face detection
├── opencv_detection.py                # OpenCV face detection logic
├── yolo_detection.py                  # YOLO-based face detection logic
├── yolov8n.pt                         # YOLOv8n model weights
├── mmod_human_face_detector.dat       # Dlib's pretrained CNN model
├── face_embeddings_vggface2.json      # Stored face embeddings in JSON format
├── requirements.txt                   # Required Python libraries
└── .gitignore
```

---

## Setup

### 1. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 3. MySQL Database Setup

Run the following SQL script to initialize the database:

```sql
CREATE DATABASE capstone_db;
USE capstone_db;

CREATE TABLE Majors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);

CREATE TABLE Students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    aua_id VARCHAR(20) UNIQUE NOT NULL,
    gender ENUM('Male', 'Female', 'Other') NOT NULL,
    email VARCHAR(100) UNIQUE,
    major_id INT,
    FOREIGN KEY (major_id) REFERENCES Majors(id)
);

CREATE TABLE Instructor (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE Courses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    subject_code VARCHAR(20) NOT NULL,
    course_code VARCHAR(20) NOT NULL,
    course_title VARCHAR(100) NOT NULL,
    room_number VARCHAR(20),
    reg_seats INT,
    instructor_id INT,
    day_of_week ENUM('MWF', 'TTh') NOT NULL,
    start_time TIME NOT NULL,
    end_time TIME NOT NULL,
    FOREIGN KEY (instructor_id) REFERENCES Instructor(id)
);

CREATE TABLE Enrollments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    UNIQUE (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES Students(id),
    FOREIGN KEY (course_id) REFERENCES Courses(id)
);

CREATE TABLE Attendance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    date DATE NOT NULL,
    status ENUM('P', 'A') NOT NULL,
    UNIQUE (student_id, course_id, date),
    FOREIGN KEY (student_id) REFERENCES Students(id),
    FOREIGN KEY (course_id) REFERENCES Courses(id)
);

INSERT INTO majors (name) VALUES
('BA in Business'),
('BS in Economics'),
('BA in English and Communications'),
('BA in Politics and Governance'),
('BS in Computer Science'),
('BS in Data Science'),
('BS in Engineering Sciences'),
('BS in Environmental and Sustainability Sciences'),
('BS in Nursing');
```

---

## Functional Overview

### Data & Embedding

* `data_insertion.py`: Populates tables from Excel
* `embedding_extraction.py`: Extracts embeddings from .json file
* `embedding_facenet.py`: Embedding generation using FaceNet + VGGFace2

### Detection Scripts

* `mtcnn_detect.py`, `dlib_cnn_detect.py`, `dlib_hog_detect.py`, `opencv_detection.py`, `yolo_detection.py`

### Comparison Scripts

* `euclidean_distance_vgg.py`, `cosine_distance_vgg.py`

### Live Attendance

* `camera_test_better.py`: Webcam detection and attendance marking

### Flask API

* `app.py`, `api_helper.py`, `camera_capture_register.py`: Registration and login system
* HTML templates: user interface for login, profile, and registration

---

## Running the App

1. Launch Flask API:

```bash
cd API
python app.py
```

2. Open in browser:
   [http://127.0.0.1:5000](http://127.0.0.1:5000)

3. Use the web UI to:

* Register new students
* Capture webcam photos
* View profile and attendance

---

## Authors

* Ruzanna Margaryan, Karen Sahakyan
  Capstone Project — BS in Data Science, AUA

---

## License

This project is for academic use only.

---

## Status

✔️ Fully functional and structured for deployment & demo
