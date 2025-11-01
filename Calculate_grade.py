jack = { "name":"Jack Frost", 
  "assignment" : [80, 50, 40, 20], 
  "test" : [75, 75], 
  "lab" : [78.20, 77.20] 
 } 
   
james = { "name":"James Potter", 
  "assignment" : [82, 56, 44, 30], 
  "test" : [80, 80], 
  "lab" : [67.90, 78.72] 
  } 
dylan = { "name" : "Dylan Rhodes", 
  "assignment" : [77, 82, 23, 39], 
  "test" : [78, 77], 
  "lab" : [80, 80] 
  } 
jess = { "name" : "Jessica Stone", 
  "assignment" : [67, 55, 77, 21], 
  "test" : [40, 50], 
  "lab" : [69, 44.56] 
 } 
   
tom = { "name" : "Tom Hanks", 
  "assignment" : [29, 89, 60, 56], 
  "test" : [65, 56], 
  "lab" : [50, 40.6] 
 } 
 
def get_average(marks):
  return sum(marks)/len(marks)

def calculate_total_average(student):
  assignment_average=get_average(student["assignment"])
  test_average=get_average(student["test"])
  lab_average=get_average(student["lab"])
  return (assignment_average*0.1 +test_average*0.7 + lab_average*0.2)


def assign_letter_grade(score):
  if score >= 90: return "A" 
  elif score >= 80: return "B" 
  elif score >= 70: return "C" 
  elif score >= 60: return "D" 
  else : return "E"

def class_average(student_list):
  pass

students=[jack,james,dylan,jess,tom]
for i in students:
  print(i["name"])
  print("Average marks is: ",calculate_total_average(i))
  print("Grade is ",assign_letter_grade(calculate_total_average(i)))
  print("\n\n")