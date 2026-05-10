# person = {"name": "Hojiakbar", 'age': 21}

# print(person.get("email", "hoji@gmail.com"))


# person = {"name": "Hoji", "age": 21, "email": "hm03@gmail.com"}
# person2 = {"name": "Nurik", "age": 20, }
# data = dict()
data = {}

name = "Islam"

data["name"] = name
print(data)


# print(person, ",", type(person))
# print(type(data))

# email_of_person = person2.get("email", "hadzhi@gmail.com")
# print(email_of_person)

# print(person["name"])

# for key in person:
#     # print()
#     print(person[key])

# print(person.keys())
# print(person.values())
# print(person.items())

# for key, value in person.items():
#     print(key, value)



# вложенные словари
person = {
    "name": "Hoji", 
    "age": 21, 
    "email": "hm03@gmail.com",
    "address": {
        "street": "ul.Sulaymanova",
        "home_number": "7",
        "country": "Kyrgyzstan",
        "date": {

        }
    },
    "programming_languages": [
        "Python",
        "JS",
        "SQL",
    ],
    23: 23,
    True: False,
    (123, 123): "wdcdw",
    14.23: 12.2322,
}

for key, value in person.items():
    print(key, value)


number = {"a": 123, "b": 100, "c": 50} # => {"a": 615, "b": 500, "c": 250}