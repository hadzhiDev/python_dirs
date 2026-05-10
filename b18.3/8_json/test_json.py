import json

file = open('8_json/test_json.json', "r")
# content = file.read()

print(json.load(file))