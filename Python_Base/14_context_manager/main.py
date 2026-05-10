import json
import os
import threading
import io
import asyncio

with open(
    '/Users/Khozhiakbar/Downloads/Projects/Back-End/Python//14_context_manager/data.json', 
    'r'
) as file:
    data = json.loads(file.read())
    # print(data)
    
with os.scandir(".") as entries :
    for entry in entries:
        t = 0
        # print(entry.name, entry.stat().st_size,)

balance_lock = threading.Lock()

# balance_lock.acquire()
# balance_lock.release()

with balance_lock: # opens automatically
    pass
    # closes automatically