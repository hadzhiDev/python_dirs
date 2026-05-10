company = [
    {"fio": "Beka", "position": "Student", "salary": 25},
    {"fio": "Nurperi", "position": "Teacher", "salary": 60},
    {"fio": "Yntymak", "position": "Student", "salary": 28},
    {"fio": "Anna", "position": "lawyer", "salary": 53},
    {"fio": "Damir", "position": "Teacher", "salary": 30},
    {"fio": "Abu", "position": "Student", "salary": 18},
    {"fio": "Ikramov", "position": "Student", "salary": 15},
    {"fio": "Mamirjan", "position": "frontend developer", "salary": 55},
    {"fio": "Ali", "position": "Businessman", "salary": 150},
    {"fio": "Emil", "position": "cryptocurrency", "salary": 70}
]

for i in range(len(company)):
    for j in range(i, len(company)):
        if company[i]['salary'] < company[j]['salary']:
            temp = company[i]
            company[i] = company[j]
            company[j] = temp

print(company)