if False:
    # this is never executed
    student_info = input("Student information: ")
    exercise_data = input("Exercises completed: ")
    exam_points_data = input("Exam points: ")
else:
    # hard-coded input
    student_info = "students1.csv"
    exercise_data = "exercises1.csv"
    exam_points_data = "exam_points1.csv"


students = {}

with open(student_info) as new_file:
    for line in new_file:
        line = line.replace("\n", "")
        parts = line.split(";")
        if parts[0] == 'id':
            continue
        full_name = parts[1] + " " + parts[2]
        students[parts[0]] = full_name


exercises = {}

with open(exercise_data) as new_file:
    for line in new_file:
        parts = line.split(";")
        amount = []
        if parts[0] == 'id':
            continue
        for part in parts[1:]:
            number = int(part)
            amount.append(number)
        exercises[parts[0]] = amount


exam_points = {}

with open(exam_points_data) as new_file:
    for line in new_file:
        parts = line.split(";")
        points = []
        if parts[0] == 'id':
            continue
        for part in parts[1:]:
            point = int(part)
            points.append(point)
        exam_points[parts[0]] = points
        # print(f"points: {points}")



# final grade = exam points + exercice points

# grade_boundaries = [(28, 5), (24, 4), (21, 3), (18, 2), (15, 1)]
grade_boundaries = [(15, 1), (18, 2), (21, 3), (24, 4), (28, 5)]

for id, name in students.items():
    if id in exercises:
        total = sum(exercises[id])
        exercise_points = total * 10 // 40
        # print(f"points for exersices: {exercise_points}")
        total_points = exercise_points + sum(exam_points[id])
        # print(f"total_points: {total_points}")
        final_grade = 0
        for limit, grade in grade_boundaries:
            if total_points >= limit:
                final_grade = grade
                # break

        print(f"{name} {final_grade}")
    else:
        print(f"{name:16} 0")


# define grade function separately for convinience

# --------------------------------------------------------------------------------
# model solution
# student_data = input("Student information: ")
# exercise_data = input("Exercises completed: ")
# exam_data = input("Exam points: ")
 
# def grade(points):
#     a = 0
#     limits = [15, 18, 21, 24, 28]
#     while a < 5 and points >= limits[a]:
#         a += 1
 
#     return a
 
# def to_points(number):
#     return number // 4
 
# students = {}
# with open(student_data) as file:
#     for row in file:
#         parts = row.split(";")
#         if parts[0] == "id":
#             continue
#         students[parts[0]] = f"{parts[1]} {parts[2].strip()}"
 
# exercises = {}
# with open(exercise_data) as file:
#     for row in file:
#         parts = row.split(";")
#         if parts[0] == "id":
#             continue
#         esum = 0
#         for i in range(1, 8):
#             esum += int(parts[i])
#         exercises[parts[0]] = esum
 
# exams = {}
# with open(exam_data) as file:
#     for row in file:
#         parts = row.split(";")
#         if parts[0] == "id":
#             continue 
#         esum = 0
#         for i in range(1, 4):
#             esum += int(parts[i])
#         exams[parts[0]] = esum
 
# for student_id, name in students.items():
#     total = exams[student_id] + to_points(exercises[student_id])
#     print(f"{name} {grade(total)}")