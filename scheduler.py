import schedule  
import time
from script import run_stock_job
from datetime import datetime

def basic_job():
    print("Job started at:", datetime.now())

# Schedule the jobs once
schedule.every().minute.do(basic_job)
schedule.every().minute.do(run_stock_job)

# Keep running forever
while True:
    schedule.run_pending()
    time.sleep(1)
