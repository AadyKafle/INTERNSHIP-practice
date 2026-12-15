import json

user = {"name": "Aaditya", "age": 24, "skills": ["Python", "FastAPI"]}

# Convert Python dictionary into JSON text
json_data = json.dumps(user)

print(json_data)
print(type(json_data))

# Convert JSON text back into a Python dictionary
python_data = json.loads(json_data)

print(python_data)
print(type(python_data))
