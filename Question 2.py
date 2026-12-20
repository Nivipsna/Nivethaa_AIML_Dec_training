student_marks = [78, 35, 92, 40, 61]
marks_tuple = tuple(student_marks)
print("Student Marks List:", student_marks)
print("List Data Type:", type(student_marks))

print("Student Marks Tuple:", marks_tuple)
print("Tuple Data Type:", type(marks_tuple))
print("Highest Marks:", max(student_marks))
print("Lowest Marks:", min(student_marks))
pass_count = (
    (student_marks[0] >= 40)
    + (student_marks[1] >= 40)
    + (student_marks[2] >= 40)
    + (student_marks[3] >= 40)
    + (student_marks[4] >= 40)
)

print("Students scoring at least 40:", pass_count)
valid_marks = (
    0 <= student_marks[0] <= 100
    and 0 <= student_marks[1] <= 100
    and 0 <= student_marks[2] <= 100
    and 0 <= student_marks[3] <= 100
    and 0 <= student_marks[4] <= 100
)

print("All marks are valid:", valid_marks)
student_marks[0] = 85
print("Modified List:", student_marks)
print("Tuple remains unchanged:", marks_tuple)
