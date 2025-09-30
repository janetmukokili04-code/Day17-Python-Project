# student_bio.py

students = [
    {"name": "Alice", "age": 20, "major": "Computer Science"},
    {"name": "Bob", "age": 21, "major": "Mechanical Engineering"},
    {"name": "Clara", "age": 22, "major": "Information Technology"},
    {"name": "David", "age": 19, "major": "Electrical Engineering"},
    {"name": "Eva", "age": 23, "major": "Data Science"}
]

for student in students:
    print(f"Student Name: {student['name']}")
    print(f"Age: {student['age']}")
    print(f"Major: {student['major']}\n")
