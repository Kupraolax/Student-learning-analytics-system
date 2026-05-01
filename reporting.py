import psycopg2
import json
import gspread
import pandas as pd

from oauth2client.service_account import ServiceAccountCredentials

def generate_and_push_report():
        conn =  psycopg2.connect(
        dbname = 'analystmind',
        user = 'postgres',
        password = 'root',
        host = 'localhost',
        port = 5432
        )

        Schoolwise_report = """SELECT  fr.school_id,fr.school_name,fr.no_of_students as registred_users, 
        count(distinct(ci.attempt_id)) as cmf_submitted, 
        count(DISTINCT case when ci.status ='Processed' THEN ci.attempt_id end) as cmf_sucessful,
        ROUND(cast(AVG(cm.wpm)as numeric),2) AS avg_wpm,
        ROUND(cast(AVG(cm.wcpm)as numeric),2) AS avg_wcpm,
        ROUND(cast(AVG(cm.pronunciation)as numeric),2) AS avg_pronunciation,
        ROUND(cast(AVG(cm.fluency)as numeric),2) AS avg_fluency
        FROM student_details as sd 
        LEFT JOIN performance_input as ci
        ON sd.id = ci.child_id
        LEFT JOIN performance_metrics as cm
        ON cm.input_Id = ci.attempt_id
        LEFT JOIN form_reesponses as fr
        ON fr.school_id = sd.school_id
        GROUP BY 1,2,3;"""

        Grade_wise_report = """SELECT s.grade,
        COUNT(DISTINCT i.child_Id) AS registered_users,
        COUNT(DISTINCT i.attempt_id) AS cmf_submitted,

        COUNT(DISTINCT CASE 
            WHEN i.status = 'Processed' THEN i.attempt_id 
        END) AS cmf_successful,

        ROUND(cast(AVG(m.wpm)as numeric),2) AS avg_wpm,
        ROUND(cast(AVG(m.wcpm)as numeric),2) AS avg_wcpm,
        ROUND(cast(AVG(m.pronunciation)as numeric),2) AS avg_pronunciation,
        ROUND(cast(AVG(m.fluency)as numeric),2) AS avg_fluency
        FROM student_details s
        LEFT JOIN performance_input i
        ON s.id = i.child_id
        LEFT JOIN performance_metrics m
        ON i.attempt_id = m.input_id
        LEFT JOIN form_reesponses as fr
        ON fr.school_id = s.school_id
        GROUP BY s.grade
        ORDER BY s.grade;"""

        df_school_wise_report = pd.read_sql_query(Schoolwise_report,conn)
        df_grade_wise_report = pd.read_sql_query(Grade_wise_report,conn)
        conn.close()

        # Converting to string
        df_school_wise_report = df_school_wise_report.astype(str)
        df_grade_wise_report = df_grade_wise_report.astype(str)

        # google sheet setup
        scope = ['https://spreadsheets.google.com/feeds', 'https://www.googleapis.com/auth/drive']
        creds = ServiceAccountCredentials.from_json_keyfile_name(r"E:\DESA\Student Learning Analytics System Project\notification-98b61-b363c2cd847a.json")
        client = gspread.authorize(creds)

        # open google sheet and select sheet
        ws = client.open_by_key('1eD5FAq7cDxovK77QCBFZvNEl7cGWjKB0DxLOgzV3HWc').worksheet("School_wise_report")
        ws.clear()

        # update the worksheet with new data
        ws.update([df_school_wise_report.columns.values.tolist()] + df_school_wise_report.values.tolist())
        print("School wise report data updated in google sheet")

        # update the gradewise report
        ws_grade = client.open_by_key('1eD5FAq7cDxovK77QCBFZvNEl7cGWjKB0DxLOgzV3HWc').worksheet("gradewise_report")
        ws_grade.clear()
        ws_grade.update([df_grade_wise_report.columns.values.tolist()] + df_grade_wise_report.values.tolist())
        print("Grade wise report data updated in google sheet")

        
