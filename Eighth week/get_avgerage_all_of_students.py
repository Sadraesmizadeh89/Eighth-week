students = [
    [12, 5, 20, 14],
    [12, 15, 20, 14],
    [12, 19, 20],
    [12, 19, 20],
    [12, 19, 20],
    [12, 19, 20],
    [12, 19, 20],
]

# محاسبه معدل هر دانش‌آموز
avg_every_students = []
for i in students:
    avg_i = sum(i) / len(i)
    avg_every_students.append(avg_i)

print(avg_every_students)

# محاسبه معدل کل همه دانش‌آموزها
total_scores = 0
total_count = 0

for student in students:
    total_scores += sum(student)
    total_count += len(student)

overall_avg = total_scores / total_count
print(overall_avg)