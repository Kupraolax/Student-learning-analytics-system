from ETL import load_student_details, load_performance_input, load_performance_metrics
from reporting import generate_and_push_report

def run_pipeline():
    load_student_details()
    print("Students details loaded successfully")
    load_performance_input()
    print("Performance details loaded successfully")
    load_performance_metrics()
    print("Performance metrics loaded successfully")
    generate_and_push_report()
    print("Reports generated and pushed to Google Sheets successfully")

if __name__ == "__main__":
    run_pipeline()
