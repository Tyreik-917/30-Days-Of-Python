dog = {
    'name':'max',
    'color':"yellow",
    'breed':'golden retreaver',
    'legs': 4,
    'age': 12
}

student = {}

student['first_name'] = "Tyreik"
student[' last_name'] = "Rogers"
student['gender'] = "male"
student['age'] = 20
student['marital_status'] = "Single"
student['skills'] = ["Python", "Java", "C++", "HTML", "Tailwind CSS", "React"]
student['country'] = "USA"
student['city'] = "New York"
student['address'] = {
    'street': 'Time Square',
    'zipcode': '02210'
    }

print(len(student))
print(type(student.get('skills')))
student['skills'].append("CSS")
print(student['skills'])
print(student.keys())
print(student.values())
print(student.items())
del student['marital_status']
print(student)
del student
print(student)