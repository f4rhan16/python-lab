students = [
  ("Rahul", 85),
  ("Anu", 95),
  ("Riya", 90)
]

students.sort(key = lambda x:x[1], reverse=True)
print("Sorted Student Records:")
for student in students:
  print(student)

print("Topper: ", students[0][0])
print("Marks: ", students[0][1])