import json

users_file = open("/Users/Khozhiakbar/Downloads/Projects/Back-End/Python/b15/json/task/users.json")
users_list = json.load(users_file)
print(users_list)
users_file.close()

scores_file = open("/Users/Khozhiakbar/Downloads/Projects/Back-End/Python/b15/json/task/scores.json")
scores_list = json.load(scores_file)
print(scores_list)
scores_file.close()

res_list = []

for user in users_list:
    for score in scores_list:
        if score["id"] == user["id"]:
            res_list.append({
                "id": user["id"],
                "name": user["name"],
                "score": score["score"]
            })

print(res_list)

new_file = open("/Users/Khozhiakbar/Downloads/Projects/Back-End/Python/b15/json/task/res.json", "w")
json.dump(res_list, new_file, ensure_ascii=False, indent=4)
