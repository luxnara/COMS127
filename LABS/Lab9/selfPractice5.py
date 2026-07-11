#Yaren Congara
#05-02-2026
#Lab 9
#Start Time: 8:00 PM
#End Time: 9:00 PM
#This code is a course planner

def addCourse(courses, courseName, credits, prerequisites):
    courses[courseName] = {
        "credits": credits,
        "prerequisites": prerequisites
    }


def hasCompletedPrereqs(completedCourses, prerequisites):
    for prereq in prerequisites:
        if prereq not in completedCourses:
            return False

    return True


def canTakeCourse(courses, completedCourses, courseName):
    if courseName not in courses:
        return "Course not found."

    prereqs = courses[courseName]["prerequisites"]

    if hasCompletedPrereqs(completedCourses, prereqs):
        return "You can take this course."
    else:
        return "You cannot take this course yet."


def getMissingPrereqs(completedCourses, prerequisites):
    missing = []

    for prereq in prerequisites:
        if prereq not in completedCourses:
            missing.append(prereq)

    return missing


def printCourseInfo(courses, completedCourses, courseName):
    if courseName not in courses:
        print("Course not found.")
        return

    course = courses[courseName]
    print("\nCourse:", courseName)
    print("Credits:", course["credits"])
    print("Prerequisites:", course["prerequisites"])

    missing = getMissingPrereqs(completedCourses, course["prerequisites"])

    if len(missing) == 0:
        print("Status: You can take this course.")
    else:
        print("Status: You cannot take this course yet.")
        print("Missing prerequisites:", missing)


def main():
    courses = {}
    completedCourses = ["COM S 1270", "MATH 1650"]

    addCourse(courses, "COM S 2270", 4, ["COM S 1270"])
    addCourse(courses, "COM S 2280", 3, ["COM S 2270"])
    addCourse(courses, "MATH 1660", 4, ["MATH 1650"])
    addCourse(courses, "STAT 3300", 3, ["MATH 1650"])

    print("Completed courses:", completedCourses)

    courseName = input("Enter a course to check: ").upper()

    printCourseInfo(courses, completedCourses, courseName)


if __name__ == "__main__":
    main()