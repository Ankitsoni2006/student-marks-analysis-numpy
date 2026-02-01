import numpy as np
#________________________________
#Data Generation
#_______________________________
np.random.seed(56) ##For reproducibility
marks = np.random.randint(0, 101, size=(5,5))
print("Marks Matrix:\n", marks)
#Averages
#_______________________________
average_student = marks.mean(axis=1)
average_subject = marks.mean(axis=0)
print("\nAverage per student:", average_student)
print("\nAverage per subject:", average_subject)
#Topper Identification
#_______________________________
total_marks = marks.sum(axis=1)
topper_index = total_marks.argmax()

print("\nTotal marks per student:", total_marks)
print("Topper index:", topper_index)

strongest = marks[topper_index].max()
weakest = marks[topper_index].min()

print("Topper's strongest subject marks:", strongest)
print("Topper's weakest subject marks:", weakest)
#Pass/Fail Analysis
#_______________________________
pass_check = np.all(marks > 35, axis=1)
print("\nPass/Fail per student:", pass_check)
#GRADE Distribution 
#_______________________________
A = (average_student >= 80)
B = (average_student >= 65) & (average_student < 80)
C = (average_student >= 50) & (average_student < 65)
D = (average_student >= 40) & (average_student < 50)
F = (average_student < 40)

print("\nGrade Counts:")
print("\nA:", A.sum(), "\nB:", B.sum(), "\nC:", C.sum(), "\nD:", D.sum(), "\nF:", F.sum())
#StoryTelling(Some useful insights)
print("\nMarks of Student 0:", marks[0])
print("Marks of Subject 3:", marks[:, 2])

failed_students = marks[~pass_check]
print("\nFailed students data:\n", failed_students)