from sqlalchemy import Column, Integer, String, ForeignKey, Enum, Date, Time, Text, UniqueConstraint
from sqlalchemy.orm import declarative_base



Base = declarative_base()

class Major(Base):
    __tablename__ = 'Majors'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)


class Student(Base):
    __tablename__ = 'Students'
    id = Column(Integer, primary_key=True)
    full_name = Column(String(100), nullable=False)
    aua_id = Column(String(20), unique=True, nullable=False)
    gender = Column(Enum('Male', 'Female', 'Other'), nullable=False)
    email = Column(String(100), unique=True)
    major_id = Column(Integer, ForeignKey('Majors.id'))

class Instructor(Base):
    __tablename__ = 'Instructor'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)

class Course(Base):
    __tablename__ = 'Courses'
    id = Column(Integer, primary_key=True)
    subject_code = Column(String(20), nullable=False)
    course_code = Column(String(20), nullable=False)
    course_title = Column(String(100), nullable=False)
    room_number = Column(String(20))
    reg_seats = Column(Integer)
    instructor_id = Column(Integer, ForeignKey('Instructor.id'))
    day_of_week = Column(Enum('MWF', 'TTh'), nullable=False)
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)


class Enrollment(Base):
    __tablename__ = 'Enrollments'
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey('Students.id'), nullable=False)
    course_id = Column(Integer, ForeignKey('Courses.id'), nullable=False)

    __table_args__ = (UniqueConstraint('student_id', 'course_id'),)

class Attendance(Base):
    __tablename__ = 'Attendance'
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey('Students.id'), nullable=False)
    course_id = Column(Integer, ForeignKey('Courses.id'), nullable=False)
    date = Column(Date, nullable=False)
    status = Column(Enum('P', 'A'), nullable=False)

    __table_args__ = (UniqueConstraint('student_id', 'course_id', 'date'),)

class Embedding(Base):
    __tablename__ = 'Embedding'
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey('Students.id'), nullable=False)
    embedding = Column(Text, nullable=False)