'''Object oriented programming'''


import csv
import Instructor from instructor.py


Instructor_list = []


with open("instructor.csv", "r", newline = "\n") as file:
    file_read = csv.reader(file)
    next(file_read, None)


    for row in file_read:
        instruct_collect = []
        instruct_collect.append(row[0])
        instruct_collect.append(int(row[1]))
        instruct_collect.append(int(row[2]))
        instruct_collect.append(int(row[3]))
        instruct_collect.append(int(row[4]))
        Instructor_list.append(Instructor(*instruct_collect))


for instruct in Instructor_list:
    print(instruct.Name)
    print(instruct.HP)
    print(Instruct)


totalHP = 0


for instruct in Instructor_list:
    totalHP = totalHP + instruct.HP


print(totalHP)
