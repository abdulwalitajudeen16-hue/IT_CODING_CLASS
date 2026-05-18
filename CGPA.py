def get_grade_point(score):
    if 70 <= score <= 100:
        return 5
    elif 60 <= score <= 69:
        return 4
    elif 50 <= score <= 59:
        return 3
    elif 45 <= score <= 49:
        return 2
    elif 40 <= score <= 44:
        return 1
    else:
        return 0


def calculate_cgpa():
    total_quality_points = 0
    total_credit_units = 0

    semesters = int(input("Enter number of semesters: "))

    for semester in range(1, semesters + 1):
        print(f"\n--- Semester {semester} ---")

        courses = int(input("Enter number of courses: "))

        for course in range(1, courses + 1):
            print(f"\nCourse {course}")

            score = int(input("Enter course score: "))
            credit_unit = int(input("Enter course unit: "))

            grade_point = get_grade_point(score)

            quality_point = grade_point * credit_unit

            total_quality_points += quality_point
            total_credit_units += credit_unit

    cgpa = total_quality_points / total_credit_units

    print("\nYour CGPA is:", round(cgpa, 2))



calculate_cgpa()