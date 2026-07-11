# Yaren Congara
# 2026-04-04
# Lab 8
# Description: This program helps the user plan study time for different subjects.
# It stores subject names and hours in a dictionary, calculates total study time,
# and finds which subject has the most studied hours.
# Start time: 8:15
# End time: 9:15

def main():
    studyPlan = {}
    numSubjects = int(input("How many subjects do you want to study? "))

    for i in range(numSubjects):
        subject = input("Enter subject name: ")
        hours = float(input("Enter studied study hours: "))
        studyPlan[subject] = hours

    totalHours = 0
    maxSubject = ""
    maxHours = -1

    for subject in studyPlan:
        print(subject, ":", studyPlan[subject], "hours")
        totalHours = totalHours + studyPlan[subject]

        if studyPlan[subject] > maxHours:
            maxHours = studyPlan[subject]
            maxSubject = subject

    print("Total study hours:", totalHours)
    print("Subject with the most study time:", maxSubject)


if __name__ == "__main__":
    main()
