from json import dumps, loads


employee_json = """{
    "id": 1,
    "first_name": "Jayne",
    "last_name": "Burchmore",
    "email": "jburchmore0@unicef.org",
    "gender": "Female",
    "yearly_salary": 78395,
    "years_of_experience": 23
  }"""

employee = loads(employee_json)
print(type(employee_json))
print(type(employee))

employee["first_name"] = "John"
employee["last_name"] = "Doe"

updated_json = dumps(employee)
print(type(updated_json), updated_json)
