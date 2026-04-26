marks=[]

for i in range(10):
    mark = float(input(f"Enter mark for student {i+1}: "))
    marks.append(mark)


maximum_mark = max(marks)
minimum_mark = min(marks)
average_mark = sum(marks) / len(marks)


print("\nStudents Overall Results:")
print("Maximum mark:", maximum_mark)
print("Minimum mark:", minimum_mark)
print("Average mark:", average_mark)
