
import datetime 


date = datetime.date(2024, 6, 1)
today = datetime.date.today()
time = datetime.time(14, 30, 0)
now = datetime.datetime.now()

now = now.strftime("%Y-%m-%d %H:%M:%S")
 

target_datetime = datetime.datetime(2030, 6, 1, 14, 30, 0)
current_datetime = datetime.datetime.now()

if target_datetime < current_datetime:
    print("The target date and time has already passed.")
else:
    print("The target date and time is in the future.")

