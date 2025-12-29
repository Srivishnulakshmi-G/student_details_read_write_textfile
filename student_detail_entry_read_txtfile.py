def view_details():
    with open("student.txt", "r") as file:
        for line in file:
            print(line, end="")
view_details()

