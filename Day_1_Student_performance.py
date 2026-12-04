# Student Records 10 students, including their names, student IDs, and marks in five subjects.

students = [
    {"id": 101, "name": "Kohli", "marks": [45, 60, 70, 35, 90]},
    {"id": 102, "name": "Mirchi", "marks": [70, 84, 36, 23, 89]},
    {"id": 103, "name": "Salaar", "marks": [55, 67, 38, 60, 30]},
    {"id": 104, "name": "Dhoni", "marks": [78, 33, 87, 54, 97]},
    {"id": 105, "name": "Rebel", "marks": [58, 33, 70, 56, 90]},
    {"id": 106, "name": "Jadeja", "marks": [45, 60, 70, 35, 90]},
    {"id": 107, "name": "Kalki", "marks": [70, 84, 36, 23, 89]},
    {"id": 108, "name": "Billa", "marks": [55, 67, 38, 60, 30]},
    {"id": 109, "name": "Yogi", "marks": [78, 33, 87, 54, 97]},
    {"id": 110, "name": "Prabha", "marks": [58, 33, 70, 56, 90]}
]

total_class_marks = 0
highest_total = 0
topper = ""

for i in students:

    total = sum(i["marks"])
    avg = total / len(i["marks"])

    total_class_marks += total

    if all(mark >= 40 for mark in i["marks"]):
        result = "Pass"
    else:
        result = "Fail"

    if avg >= 90:
        grade = "A"
    elif avg >= 75:
        grade = "B"
    elif avg >= 60:
        grade = "C"
    elif avg >= 40:
        grade = "D"
    else:
        grade = "Fail"

    if total > highest_total:
        highest_total = total
        topper = i["name"]

    print("Student ID:", i["id"])
    print("Name:", i["name"])
    print("Marks:", i["marks"])
    print("Total:", total)
    print("Average:", round(avg, 2))
    print("Result:", result)
    print("Grade:", grade)


print("\nHighest Scoring Student:")
print("Name:", topper)
print("Total Marks:", highest_total)


print("\nStudents who failed in at least one subject:")

for i in students:
    if any(mark < 40 for mark in i["marks"]):
        print(i["name"])


class_avg = total_class_marks / (len(students) * 5)

print("\nOverall Class Average:", round(class_avg, 2))


print("\nStudents scoring above class average:")

for i in students:
    avg = sum(i["marks"]) / len(i["marks"])

    if avg > class_avg:
        print(i["name"], "Average:", round(avg, 2))
