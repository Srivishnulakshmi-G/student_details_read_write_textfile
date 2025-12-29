with open("student.txt","a") as file:
      name = input("Enter student name: ")
      age = input("Enter age: ")
      course = input("Enter course: ")
      file.write("Name: "+ name + "\n")
      file.write("Age: "+ age + "\n")
      file.write("course: "+ course + "\n")
print("student detail added successfully")


def add_student():
    
    with open("student.txt","a") as file:
      name = input("Enter student name: ")
      age = input("Enter age: ")
      course = input("Enter course: ")
      
      file.write(name + "," + age + "," + course + "\n")
add_student()
print("student detail added successfully\n")

