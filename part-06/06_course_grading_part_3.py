if True:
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
        if parts[0] == "id":
            continue
        full_name = parts[1] + " " + parts[2]
        students[parts[0]] = full_name


exercises = {}

with open(exercise_data) as new_file:
    for line in new_file:
        parts = line.split(";")
        amount = []
        if parts[0] == "id":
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
        if parts[0] == "id":
            continue
        for part in parts[1:]:
            point = int(part)
            points.append(point)
        exam_points[parts[0]] = points
        # print(f"points: {points}")


# final grade = exam points + exercice points

# grade_boundaries = [(28, 5), (24, 4), (21, 3), (18, 2), (15, 1)]
grade_boundaries = [(15, 1), (18, 2), (21, 3), (24, 4), (28, 5)]


n = "name"
stat_1 = "exec_nbr"
stat_2 = "exec_pts."
stat_3 = "exm_pts."
stat_4 = "tot_pts."
stat_5 = "grade"
print(f"{n:30}{stat_1:10}{stat_2:10}{stat_3:10}{stat_4:10}{stat_5:10}")

for st_id, name in students.items():
    if st_id in exercises:
        total = sum(exercises[st_id])
        exercise_points = total * 10 // 40
        # print(f"points for exersices: {exercise_points}")
        total_points = exercise_points + sum(exam_points[st_id])
        # print(f"total_points: {total_points}")
        final_grade = 0
        for limit, grade in grade_boundaries:
            if total_points >= limit:
                final_grade = grade
                # break

        print(
            f"{name:30}{total:<10}{exercise_points:<10}{sum(exam_points[st_id]):<10}{total_points:<10}{final_grade:<10}"
        )
    else:
        print(f"{name:30} 0")
