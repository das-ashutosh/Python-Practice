courses = {
    "Python": [],
    "Java": [],
    "Data Science": [],
    "Machine Learning": []
}

while True:
    print("\nAvailable Courses:")
    for course in courses:
        print("-", course)

    name = input("\nEnter student name (or exit): ")

    if name.lower() == "exit":
        break

    course = input("Enter course name: ")

    if course in courses:
        if name not in courses[course]:
            courses[course].append(name)
            print("Enrollment successful")
        else:
            print("Student already enrolled")
    else:
        print("Course not available")

print("\nEnrollment Report")

for course, students in courses.items():
    print(course, ":", students)
