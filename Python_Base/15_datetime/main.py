from datetime import datetime, timedelta, timezone

print(datetime.now().time())
print(datetime.now().tzinfo)

now = datetime.now()
planned_date = datetime(2023, 12, 15, 12, 0)

print(now, planned_date)
print(datetime)

res = now + timedelta(days=28, hours=12, minutes=2)

print( res )

print( planned_date - now )