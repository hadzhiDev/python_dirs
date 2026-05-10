import json

file = open('/Users/Khozhiakbar/Downloads/Projects/Back-End/Python/13_json/data.json', 'r')
data = file.read()
res = json.loads(data)
file.close()
file = open('/Users/Khozhiakbar/Downloads/Projects/Back-End/Python/13_json/data.json', 'w')
res['age'] = 12
file.write(json.dumps(res))
