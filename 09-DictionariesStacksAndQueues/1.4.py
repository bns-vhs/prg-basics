person = {
    "name": "Marek",
    "surname": "Banach",
    "age": 25,
    "hobby": ["swimming","excursions"],
    "married": True,
    "phone":{"landline":"123444321","mobile":"777888999"}
}

print(person["name"])
print(person["hobby"][0])

for key, value in person.items():
    print(f"{key}: {value}")

person["surname"] = "Nowak"

person["married"] = False

person["gender"] = "male"

person["hobby"] += ["bicycle"]

person['phone']['workphone'] = '555666777'

for thing in person:
    print(thing)

for thing in person.values():
    print(thing)

for key, value in person.items():
    print(f"{key}: {value}")