# open files for reading and writing
grades = open("data/grades.txt", "r")
corrected_grades = open("results/corrected_grades.txt", "w")

# read file - line by line
for line in grades:
    line = line.rstrip("\n") # remove "\n" in the end of the line
    name, space, grade = line.partition(" ") # extract the name and the grade in each line
    grade = int(grade)
  
    # correct the grades
    if grade > 95:
        new_grade = grade - 1
    elif grade < 75:
        new_grade = int(1.04 * grade)
    else: 
        new_grade = grade
  
    corrected_grades.write (name+" "+str(new_grade)+"\n")

print ("Done!")

grades.close()

corrected_grades.close()