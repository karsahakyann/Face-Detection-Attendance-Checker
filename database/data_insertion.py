import os
import pandas as pd
from sqlalchemy import create_engine, text

excel_path = os.path.join(os.path.dirname(__file__), 'Data.xlsx')
engine = create_engine("mysql+pymysql://root@localhost:3306/capstone_db")


def clean_dataframe(df):
    for col in df.columns:
        if df[col].dtype == "object":
            df[col] = df[col].astype(str).str.strip()
    return df

def insert_instructors():
    df = pd.read_excel(excel_path, sheet_name='Sheet2')
    df = clean_dataframe(df)

    with engine.connect() as conn:
        conn.execute(text("DELETE FROM Courses"))
        conn.execute(text("DELETE FROM Instructor"))
        conn.execute(text("ALTER TABLE Instructor AUTO_INCREMENT = 1"))

    df.to_sql(name='Instructor', con=engine, if_exists='append', index=False)
    print("Instructors inserted successfully!")


def insert_courses():
    df = pd.read_excel(excel_path, sheet_name='Sheet1')
    df = clean_dataframe(df)
    if 'id' in df.columns:
        df = df.drop(columns=['id'])

    with engine.connect() as conn:
        conn.execute(text("ALTER TABLE Courses AUTO_INCREMENT = 1"))

    df.to_sql(name='Courses', con=engine, if_exists='append', index=False)
    print("Courses inserted successfully!")


def insert_students():
    df = pd.read_excel(excel_path, sheet_name='Sheet4')
    df = clean_dataframe(df)
    if 'id' in df.columns:
        df = df.drop(columns=['id'])

    with engine.connect() as conn:
        conn.execute(text("ALTER TABLE Students AUTO_INCREMENT = 1"))

    df.to_sql(name='Students', con=engine, if_exists='append', index=False)
    print("Students inserted successfully!")


def insert_enrollments():
    df = pd.read_excel(excel_path, sheet_name='Sheet3')
    df = clean_dataframe(df)
    if 'id' in df.columns:
        df = df.drop(columns=['id'])

    with engine.connect() as conn:
        conn.execute(text("ALTER TABLE Enrollments AUTO_INCREMENT = 1"))

    df.to_sql(name='Enrollments', con=engine, if_exists='append', index=False)
    print("Enrollments inserted successfully!")

def insert_attendance():
    df = pd.read_excel(excel_path, sheet_name='Sheet5')
    df = clean_dataframe(df)
    if 'id' in df.columns:
        df = df.drop(columns=['id'])

    with engine.connect() as conn:
        conn.execute(text("ALTER TABLE Attendance AUTO_INCREMENT = 1"))

    df.to_sql(name='Attendance', con=engine, if_exists='append', index=False)
    print("Attendance inserted successfully!")


if __name__ == "__main__":
    insert_instructors()
    insert_courses()
    insert_students()
    insert_enrollments()
    insert_attendance()