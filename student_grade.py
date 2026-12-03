
marks=[]

for i in range(5):
    num = int(input(f"Enter the mark for subject {i + 1}: "))
    marks.append(num)


total_marks = sum(marks)

def calculate_average(total):
 average = total / 5
 return average

average = calculate_average(total_marks)

print("Average Marks: ",average)


def get_grade(average):

 if average >= 90:
     print("Grade: A")
 elif 80 <= average < 90:
    print("Grade: B")
 elif 70 <= average < 80:
  print("Grade: C")
 elif 60 <= average < 70:
  print("Grade: D")
 else:
  print("Failed")

get_grade(int(average))


  
 