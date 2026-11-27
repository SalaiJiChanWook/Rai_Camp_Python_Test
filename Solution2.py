students = [
    ["Ploy", [80, 75, 90]],
    ["Bank", [40, 50, 60]],
    ["Mind", [95, 88, 92]],
    ["Ton", [30, 45, 20]],
]
log_flag = False
pass_count = 0
highest_avg = 0
highest_name = ""
pass_Students = []
Highest_student = ''
for student in students:
    name = student[0]
    scores = student[1]
    total = 0
    for s in scores:
        total = total + s
    avg = total / len(scores)
    if avg >= 50: #
        pass_count = pass_count + 1
        pass_Students.append(student[0])
    if avg > highest_avg:
        highest_avg = avg
        highest_name = name

record = []
for i in range(len(students)):
    record.append(students[i][0])

print("Students passed:", pass_count)
print("Top student:", highest_name, "with average", highest_avg)
print("All students:", record)
print("Students who passed the exam:", pass_Students)