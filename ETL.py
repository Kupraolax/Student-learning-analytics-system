import psycopg2
import json
import gspread

from oauth2client.service_account import ServiceAccountCredentials

def get_connection():
    return psycopg2.connect(
        dbname = 'analystmind',
        user = 'postgres',
        password = 'root',
        host = 'localhost',
        port = 5432
    )
def load_student_details():
    conn = get_connection()
    cursor = conn.cursor()
    with open(r"E:\DESA\Student Learning Analytics System Project\StudentDetails.json", "r") as f:
        data = json.load(f)
        for row in data:
            cursor.execute("""INSERT INTO student_details (id, name, contact_number, email_id, school_id, grade)
                           VALUES (%s,%s,%s,%s,%s,%s) on conflict (id) do nothing""",
                           (
                                row.get('id'),
                                row.get('name'),
                                row.get('contact_number'),
                                row.get('email_id'),
                                row.get('school_id'),
                                row.get('grade')
                           )

            )
    conn.commit()
    cursor.close()
    conn.close()
    print("Data loaded successfully into student_details table")

load_student_details()
    
def load_performance_input():
    conn = get_connection()
    cursor = conn.cursor()
    with open(r"E:\DESA\Student Learning Analytics System Project\PerformanceInput.json", "r") as f:
        data = json.load(f)
        for row in data:
            cursor.execute("""INSERT INTO performance_input (attempt_id, child_id, school_id, submitted_at, status)
                           VALUES (%s,%s,%s,%s,%s) on conflict (attempt_id) do nothing""",
                           (
                                row.get('id'),
                                row.get('child_id'),
                                row.get('school_id'),
                                row.get('submitted_at'),
                                row.get('status')
                           )

            )
    conn.commit()
    cursor.close()
    conn.close()
    print("Data loaded successfully into performance_input table")

load_performance_input()

def load_performance_metrics():
    conn = get_connection()
    cursor = conn.cursor()
    with open(r"E:\DESA\Student Learning Analytics System Project\PerformanceMetrics.json", "r") as f:
        data = json.load(f)
        for row in data:
            cursor.execute("""INSERT INTO performance_metrics (metric_id, input_id, processed_date, wpm, wcpm, pronunciation, fluency, noise)
                           VALUES (%s,%s,%s,%s,%s,%s,%s,%s) on conflict (metric_id) do nothing""",
                           (
                                row.get('id'),
                                row.get('input_id'),
                                row.get('processed_date'),
                                row.get('wpm'),
                                row.get('wcpm'),
                                row.get('pronunciation'),
                                row.get('fluency'),
                                row.get('noise')
                           )

            )
    conn.commit()
    cursor.close()
    conn.close()
    print("Data loaded successfully into performance_metrics table")

load_performance_metrics()


def load_from_response():
    conn = get_connection()
    curr = conn.cursor()
    gc = gspread.service_account(filename=r"E:\DESA\Student Learning Analytics System Project\notification-98b61-b363c2cd847a.json")
    sh = gc.open_by_key("1trFQmXRIEcR_4IuIJ-Bl-ChEI0vrnsvguUx0FASk6xg")
    worksheet = sh.worksheet("FormResponse")

    data = worksheet.get_all_records()
    for row in data:
            curr.execute("""INSERT INTO form_reesponses (form_submission_date, school_id, school_name, city, state, contact_number, email_id, no_of_students)
                           VALUES (%s,%s,%s,%s,%s,%s,%s,%s) on conflict (school_id) do nothing""",
                           (
                                row.get('form_submission_date'),
                                row.get('school_id'),
                                row.get('school_name'),
                                row.get('city'),
                                row.get('state'),
                                row.get('contact_number'),
                                row.get('email_id'),
                                row.get('no_of_students')
                           )
            )
    conn.commit()
    curr.close()
    conn.close()
    print("Data loaded successfully from google sheet into form_reesponses table")

load_from_response()
